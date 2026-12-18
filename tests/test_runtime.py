import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from test_compiler import synthetic_release

from runtime.__main__ import main
from runtime.deepseek import DeepSeekAdapter
from runtime.preview import preview
from runtime.verifier import answer_result, references
from scripts.compile_packet import KIT, ROOT, Refusal, compile_packet, load_graph


def response(content, finish="stop", status=200):
    reply = MagicMock(status=status)
    reply.read.return_value = json.dumps(
        {"choices": [{"finish_reason": finish, "message": {"content": content}}]}
    ).encode()
    return reply


def cli(*args):
    out, err = io.StringIO(), io.StringIO()
    with (
        patch.object(sys, "argv", ["runtime", *args]),
        redirect_stdout(out),
        redirect_stderr(err),
    ):
        code = main()
    return code, out.getvalue(), err.getvalue()


@patch.dict(os.environ, {"DEEPSEEK_API_KEY": "test-only"})
@patch("runtime.deepseek.HTTPSConnection")
class RuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph, cls.manifest = synthetic_release()
        cls.packet = compile_packet(cls.graph, "A027", manifest=cls.manifest)
        cls.draft = compile_packet(load_graph(KIT), "A027", demo=True)
        texts = [
            "In the author's view, productivity need not increase free time. Targets may rise.",
            "The author suggests shorter hours can let workers benefit, depending on institutions.",
        ]
        cls.candidate = {
            "statements": [
                {
                    "atom_id": a["atom_id"],
                    "claim_kind": a["claim_kind"],
                    "source_refs": references(a),
                    "text": t,
                }
                for a, t in zip(cls.packet["knowledge"], texts, strict=True)
            ]
        }
        cls.review = {
            "checks": [
                {
                    "atom_id": a["atom_id"],
                    "supported": True,
                    "scope_preserved": True,
                    "attribution_preserved": True,
                    "challenges_preserved": True,
                    "relevant": True,
                }
                for a in cls.packet["knowledge"]
            ]
        }

    def test_demo_snapshot(self, http):
        code, out, err = cli(
            "--demo",
            "--json",
            "--audience",
            "engineer",
            "Why am I still busy when I code faster?",
        )
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(
            json.loads(out),
            json.loads(
                (ROOT / "examples/answer-productivity.json").read_text(encoding="utf8")
            ),
        )
        self.assertEqual(json.loads(out)["verification"], "demo_unverified")
        http.assert_not_called()

    def test_presentations(self, http):
        variants = set()
        for language in ("en", "zh-Hans"):
            for audience in ("engineer", "parent", "student", "general"):
                packet = deepcopy(self.draft)
                packet["request"].update(language=language, audience=audience)
                result = answer_result(packet, preview(packet))
                variants.add(result["response_text"])
                self.assertEqual(result["used_atoms"], ["A027", "A028"])
        self.assertEqual(len(variants), 8)
        http.assert_not_called()

    def test_no_draft_or_unverified_transfer(self, http):
        self.assertEqual(cli("--deepseek", "A027")[:2], (2, ""))
        with self.assertRaisesRegex(Refusal, "not_eligible"):
            DeepSeekAdapter().generate(self.draft)
        packet = deepcopy(self.packet)
        next(iter(packet["citation_manifest"].values()))["verified"] = False
        with self.assertRaisesRegex(Refusal, "source_not_approved"):
            DeepSeekAdapter().generate(packet)
        http.assert_not_called()

    def test_end_to_end_mocked_transport(self, http):
        conn = http.return_value
        conn.getresponse.side_effect = [
            response(json.dumps(self.candidate)),
            response(json.dumps(self.review)),
        ]
        with TemporaryDirectory() as folder:
            graph = Path(folder) / "reviewed.ttl"
            manifest = Path(folder) / "manifest.json"
            self.graph.serialize(destination=graph, format="turtle")
            manifest.write_text(json.dumps(self.manifest))
            code, out, err = cli(
                "--deepseek",
                "--graph",
                str(graph),
                "--manifest",
                str(manifest),
                "--json",
                "A027",
            )
        self.assertEqual((code, err), (0, ""))
        answer = json.loads(out)
        self.assertEqual(answer["verification"], "packet_checked")
        self.assertEqual(answer["corpus_release"], self.packet["corpus_release"])
        self.assertIn("[A028]", answer["response_text"])
        self.assertEqual(
            answer["cited_sources"], list(self.packet["citation_manifest"])
        )
        self.assertEqual(conn.request.call_count, 2)
        for call in conn.request.call_args_list:
            self.assertEqual(call.args, ("POST", "/chat/completions"))
            body = json.loads(call.kwargs["body"])
            self.assertEqual(body["response_format"], {"type": "json_object"})
            self.assertEqual(body["model"], "deepseek-flash")
            self.assertNotIn("test-only", str(body))
        self.assertEqual(
            json.loads(body["messages"][1]["content"])["statements"],
            self.candidate["statements"],
        )

    def test_bad_citations_and_omissions(self, http):
        for change in [
            {"claim_kind": "Empirical"},
            {"atom_id": "A123"},
            {"source_refs": ["made-up"]},
            {"text": "Study [55]"},
            {"text": "See https://example.org"},
            {"text": ""},
            {"response_text": "unbound prose"},
        ]:
            bad = deepcopy(self.candidate)
            bad["statements"][0].update(change)
            with self.subTest(change=change), self.assertRaises(Refusal):
                answer_result(self.packet, bad, adapter=DeepSeekAdapter())
        with self.assertRaisesRegex(Refusal, "incomplete_answer"):
            answer_result(
                self.packet,
                {"statements": self.candidate["statements"][:1]},
                adapter=DeepSeekAdapter(),
            )
        http.assert_not_called()

    def test_review_must_pass_every_check(self, http):
        for flag in (
            "supported",
            "scope_preserved",
            "attribution_preserved",
            "challenges_preserved",
            "relevant",
        ):
            rejected = deepcopy(self.review)
            rejected["checks"][0][flag] = False
            http.return_value.getresponse.return_value = response(json.dumps(rejected))
            with (
                self.subTest(flag=flag),
                self.assertRaisesRegex(Refusal, "semantic_review_failed"),
            ):
                answer_result(self.packet, self.candidate, adapter=DeepSeekAdapter())

    def test_failed_review_suppresses_prose(self, http):
        http.return_value.getresponse.side_effect = [
            response(json.dumps(self.candidate)),
            response('{"checks":[]}'),
        ]
        with patch("runtime.__main__.compile_packet", return_value=self.packet):
            code, out, err = cli("--deepseek", "A027")
        self.assertEqual((code, out), (2, ""))
        self.assertEqual(json.loads(err), {"refused": "incomplete_review"})

    def test_provider_errors(self, http):
        for reply, reason in [
            (response("  "), "empty_response"),
            (response("oops"), "invalid_response"),
            (response('{"a":1,"a":2}'), "duplicate_field"),
            (response("{}", "length"), "incomplete_response"),
            (response("secret", status=429), "deepseek_http_429"),
        ]:
            http.return_value.getresponse.return_value = reply
            with self.subTest(reason=reason), self.assertRaisesRegex(Refusal, reason):
                DeepSeekAdapter().generate(self.packet)
        http.return_value.getresponse.side_effect = TimeoutError()
        with self.assertRaisesRegex(Refusal, "deepseek_unavailable"):
            DeepSeekAdapter().generate(self.packet)

    def test_key_required(self, http):
        with (
            patch.dict(os.environ, {"DEEPSEEK_API_KEY": ""}),
            self.assertRaisesRegex(Refusal, "missing_deepseek_key"),
        ):
            DeepSeekAdapter().generate(self.packet)
        http.assert_not_called()
