"""Build a single offline reader from the pinned AMO demo and its previews."""

import json
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from runtime.preview import preview
from runtime.verifier import answer_result
from scripts.compile_packet import AUDIENCES, KIT, ROOT, compile_packet, load_graph


def build():
    graph = load_graph(KIT)
    readings = {}
    for lang in ("en", "zh-Hans"):
        readings[lang] = {}
        for audience in AUDIENCES:
            packet = compile_packet(
                graph, "A027", audience=audience, language=lang, demo=True
            )
            result = answer_result(packet, preview(packet))
            readings[lang][audience] = {
                s["atom_id"]: s["text"] for s in result["statements"]
            }

    # The editorial translations and the source panel are specific to this kit.
    (source,) = packet["citation_manifest"]
    main, limit = packet["knowledge"]
    (edge,) = packet["relations"]
    if (
        main["atom_id"],
        limit["atom_id"],
        edge["subject"],
        edge["object"],
        edge["predicate"],
    ) != ("A027", "A028", "A028", "A027", "Qualifies"):
        raise ValueError("Review reader translations and atom links")
    if any(
        row["source_refs"] != [source] for row in [main, limit, edge, *main["evidence"]]
    ):
        raise ValueError("Review source trail before rebuilding")
    data = {"readings": readings}
    for field in ("knowledge", "relations", "citation_manifest", "corpus_release"):
        data[field] = packet[field]
    template = (ROOT / "book/reader.html").read_text(encoding="utf8")
    payload = json.dumps(data, ensure_ascii=False, sort_keys=True).replace(
        "<", r"\u003c"
    )
    return template.replace("AMO_DATA_PLACEHOLDER", payload)


if __name__ == "__main__":
    html = build().encode("utf8")
    (ROOT / "docs/index.html").write_bytes(html)
    with ZipFile(ROOT / "book/Agentic-Book.zip", "w") as archive:
        entry = ZipInfo("Agentic-Book.html")
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, html, compress_type=ZIP_DEFLATED)
