"""Verify structured answers against a freshly compiled packet before rendering."""

import re

from scripts.compile_packet import Refusal


def require_public(packet):
    if (
        packet["mode"] != "strict"
        or packet["eligible_for_generation"] is not True
        or not packet["knowledge"]
        or not packet["citation_manifest"]
    ):
        raise Refusal("not_eligible")
    for row in [*packet["knowledge"], *packet["relations"]]:
        if row["status"] != "Published":
            raise Refusal("unpublished_record")
        for record in [row, *row.get("evidence", [])]:
            if not record["source_refs"]:
                raise Refusal("missing_source")
            for ref in record["source_refs"]:
                source = packet["citation_manifest"].get(ref, {})
                if (
                    source.get("verified") is not True
                    or source.get("public") is not True
                    or not source.get("license")
                    or not source.get("locator")
                    or source["locator"].strip().casefold().startswith("demo:")
                ):
                    raise Refusal("source_not_approved")


def references(atom):
    return sorted(set(atom["source_refs"] + atom["evidence_refs"]))


def check_statements(packet, candidate):
    """Allow no unbound prose. All selected atoms, including qualifiers, must appear."""
    if not isinstance(candidate, dict) or set(candidate) != {"statements"}:
        raise Refusal("invalid_answer")
    statements = candidate["statements"]
    order = packet["answer_plan"]["order"]
    if not isinstance(statements, list) or len(statements) != len(order):
        raise Refusal("incomplete_answer")
    atoms = {a["atom_id"]: a for a in packet["knowledge"]}
    if any(q not in atoms for a in atoms.values() for q in a["qualifiers"]):
        raise Refusal("unresolved_qualifier")
    for key, item in zip(order, statements, strict=True):
        if not isinstance(item, dict) or set(item) != {
            "atom_id",
            "claim_kind",
            "source_refs",
            "text",
        }:
            raise Refusal("invalid_statement")
        atom = atoms[key]
        if item["atom_id"] != key or item["claim_kind"] != atom["claim_kind"]:
            raise Refusal("attribution_mismatch")
        if item["source_refs"] != references(atom):
            raise Refusal("citation_mismatch")
        text = item["text"]
        if not isinstance(text, str) or not text.strip() or len(text) > 1200:
            raise Refusal("invalid_text")
        # Citations are rendered by the application, never by the model.
        if re.search(
            r"[\[\]【】\x00-\x1f]|https?://|www\.|\bdoi\b|\b10\.\d{4,9}/", text, re.IGNORECASE
        ):
            raise Refusal("inline_reference_or_control")
    return statements


def check_review(statements, review):
    if not isinstance(review, dict) or set(review) != {"checks"}:
        raise Refusal("invalid_review")
    checks = review["checks"]
    if not isinstance(checks, list) or len(checks) != len(statements):
        raise Refusal("incomplete_review")
    for claim, verdict in zip(statements, checks, strict=True):
        flags = {
            "supported",
            "scope_preserved",
            "attribution_preserved",
            "challenges_preserved",
            "relevant",
        }
        if (
            not isinstance(verdict, dict)
            or set(verdict) != flags | {"atom_id"}
            or verdict["atom_id"] != claim["atom_id"]
            or any(verdict[f] is not True for f in flags)
        ):
            raise Refusal("semantic_review_failed")


def answer_result(packet, candidate, *, adapter=None):
    """Only a live, separately reviewed answer can receive packet_checked status."""
    demo = adapter is None
    if demo:
        if packet["mode"] != "demo":
            raise Refusal("preview_only")
    else:
        require_public(packet)
    statements = check_statements(packet, candidate)
    if not demo:
        check_review(statements, adapter.review(packet, statements))
    zh = packet["request"]["language"] == "zh-Hans"
    if demo:
        notice = (
            "演示草稿，来源未经核实。"
            if zh
            else "Draft preview. Sources are simulated."
        )
    else:
        notice = (
            "已对照知识包检查，未独立核实事实。"
            if zh
            else "Checked against the packet. No independent fact check."
        )
    sources = packet["citation_manifest"]
    cited = sorted({ref for s in statements for ref in s["source_refs"]})
    lines = [s["text"] + " [" + s["atom_id"] + "]" for s in statements]
    return {
        "response_text": "\n\n".join([notice, *lines]),
        "verification": "demo_unverified" if demo else "packet_checked",
        "model": "offline-template" if demo else adapter.model,
        "corpus_release": packet["corpus_release"],
        "request": packet["request"],
        "used_atoms": [s["atom_id"] for s in statements],
        "cited_sources": cited,
        "citations": {key: sources[key] for key in cited},
        "statements": [
            {
                **s,
                "revision": atom["revision"],
                "attributed_to": atom["attributed_to"],
                "scope": atom["scope"],
            }
            for s, atom in zip(statements, packet["knowledge"], strict=True)
        ],
        "unsupported_claims": None if demo else [],
        "uncertainties": [notice],
    }
