import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from rdflib import DCTERMS, PROV, RDF, Literal, URIRef

from scripts.compile_packet import (
    AMO,
    KIT,
    ROOT,
    Refusal,
    compile_packet,
    load_graph,
    release_id,
)


def synthetic_release():
    """Exercise editorial gates in memory only. No kit files are changed."""
    graph = load_graph(KIT)
    for node in list(graph.subjects(AMO.reviewStatus, AMO.Draft)):
        graph.set((node, AMO.reviewStatus, AMO.Published))
    source = graph.value(predicate=RDF.type, object=AMO.Source)
    graph.set((source, AMO.locator, Literal("fixture.txt#p1")))
    entry = {
        "public": True,
        "verified": True,
        "license": "CC-BY-4.0",
        "locator": "fixture.txt#p1",
    }
    return graph, {"corpus_release": release_id(graph), "sources": {str(source): entry}}


class CompilerTests(unittest.TestCase):
    def test_snapshot_and_portability(self):
        expected = json.loads(
            (ROOT / "examples/packet-productivity.json").read_text(encoding="utf8")
        )
        for path in (KIT, KIT.with_suffix(".ttl")):
            graph = load_graph(path)
            before = set(graph)
            result = compile_packet(
                graph, expected["request"]["question"], demo=True, audience="engineer"
            )
            self.assertEqual(set(graph), before)
            self.assertEqual(result, expected)
            self.assertFalse(result["eligible_for_generation"])
            self.assertFalse(
                next(iter(result["citation_manifest"].values()))["verified"]
            )
            main, qualifier = result["knowledge"]
            self.assertEqual(main["qualifiers"], [qualifier["atom_id"]])
            self.assertEqual(
                {item["role"] for item in main["evidence"]}, {"support", "challenge"}
            )

    def test_two_audiences_same_knowledge(self):
        graph = load_graph(KIT)
        parent = compile_packet(
            graph,
            "AI 提高生产率，为什么我还是很忙？",
            audience="parent",
            language="zh-Hans",
            demo=True,
        )
        engineer = compile_packet(graph, "A027", audience="engineer", demo=True)
        self.assertEqual(parent["knowledge"], engineer["knowledge"])
        self.assertNotEqual(parent["answer_plan"], engineer["answer_plan"])
        self.assertEqual(parent["request"]["language"], "zh-Hans")

    def test_reverse_lookup_preserves_direction(self):
        packet = compile_packet(load_graph(KIT), "A028", demo=True)
        self.assertEqual(packet["answer_plan"]["order"], ["A028", "A027"])
        self.assertEqual(packet["relations"][0]["subject"], "A028")
        self.assertEqual(packet["knowledge"][0]["qualifiers"], [])

    def test_cli_refuses_drafts_without_output(self):
        run = subprocess.run(
            [sys.executable, "-m", "scripts.compile_packet", "A027"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.returncode, 2)
        self.assertEqual(run.stdout, "")
        self.assertEqual(json.loads(run.stderr)["refused"], "unpublished_record")

    def test_no_guessing_or_truncation(self):
        graph = load_graph(KIT)
        with self.assertRaisesRegex(Refusal, "no_match"):
            compile_packet(graph, "How far is Neptune?", demo=True)
        with self.assertRaisesRegex(Refusal, "context_exceeds_budget"):
            compile_packet(graph, "A027", demo=True, max_atoms=1)

    def test_strict_and_stale_release(self):
        graph, manifest = synthetic_release()
        result = compile_packet(graph, "A027", manifest=manifest)
        self.assertTrue(result["eligible_for_generation"])
        self.assertTrue(
            all(c["verified"] for c in result["citation_manifest"].values())
        )
        atom = graph.value(predicate=DCTERMS.identifier, object=Literal("A028"))
        graph.set((atom, AMO.revision, Literal("later")))
        with self.assertRaisesRegex(Refusal, "release_not_approved"):
            compile_packet(graph, "A027", manifest=manifest)
        with self.assertRaisesRegex(Refusal, "demo_requires_reference_kit"):
            compile_packet(graph, "A027", demo=True)

    def test_published_is_not_source_verification(self):
        graph, manifest = synthetic_release()
        source = next(iter(manifest["sources"]))
        entry = manifest["sources"][source]
        for field, bad in [
            ("verified", False),
            ("verified", "true"),
            ("public", False),
            ("license", ""),
            ("locator", "wrong"),
        ]:
            with (
                self.subTest(field=field),
                self.assertRaisesRegex(Refusal, "source_not_approved"),
            ):
                changed = {**manifest, "sources": {source: {**entry, field: bad}}}
                compile_packet(graph, "A027", manifest=changed)

    def test_unapproved_counterevidence(self):
        graph, manifest = synthetic_release()
        other = URIRef("https://example.org/restricted")
        graph.add((other, RDF.type, AMO.Source))
        graph.add((other, DCTERMS.title, Literal("Private")))
        graph.add((other, AMO.locator, Literal("private.txt#p3")))
        challenge = next(graph.objects(None, AMO.challengedBy))
        graph.set((challenge, AMO.sourceRecord, other))
        manifest["corpus_release"] = release_id(graph)
        with self.assertRaisesRegex(Refusal, "source_not_approved"):
            compile_packet(graph, "A027", manifest=manifest)

    def test_invalid_graph(self):
        graph = load_graph(KIT)
        graph.remove((None, PROV.wasDerivedFrom, None))
        with self.assertRaisesRegex(Refusal, "shacl_failed"):
            compile_packet(graph, "A027", demo=True)

    def test_remote_context_refused_before_parsing(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "input.jsonld"
            path.write_text('{"@context":"https://example.org/context"}')
            with self.assertRaisesRegex(Refusal, "inline_prefixes_required"):
                load_graph(path)
