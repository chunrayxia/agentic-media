"""Run a local draft preview or explicitly send an approved packet to DeepSeek."""

import argparse
import json
import sys
from pathlib import Path

from rdflib.exceptions import ParserError
from rdflib.plugins.parsers.notation3 import BadSyntax

from runtime.deepseek import DeepSeekAdapter, unique_fields
from runtime.preview import preview
from runtime.verifier import answer_result
from scripts.compile_packet import AUDIENCES, KIT, Refusal, compile_packet, load_graph


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--demo", action="store_true", help="Offline, scripted kit preview"
    )
    mode.add_argument(
        "--deepseek",
        action="store_true",
        help="Send approved packet and question for generation and review (billable)",
    )
    parser.add_argument("question")
    parser.add_argument("--graph", type=Path, default=KIT)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--audience", choices=AUDIENCES, default="general")
    parser.add_argument("--language", choices=["en", "zh-Hans"], default="en")
    parser.add_argument(
        "--json", action="store_true", help="Print the traceable AnswerResult"
    )
    args = parser.parse_args()
    try:
        manifest = (
            json.loads(
                args.manifest.read_text(encoding="utf8"),
                object_pairs_hook=unique_fields,
            )
            if args.manifest
            else None
        )
        packet = compile_packet(
            load_graph(args.graph),
            args.question,
            audience=args.audience,
            language=args.language,
            demo=args.demo,
            manifest=manifest,
        )
        if args.demo:
            result = answer_result(packet, preview(packet))
        else:
            adapter = DeepSeekAdapter()
            result = answer_result(packet, adapter.generate(packet), adapter=adapter)
        print(
            json.dumps(result, ensure_ascii=False, indent=2)
            if args.json
            else result["response_text"]
        )
    except (OSError, ValueError, ParserError, BadSyntax) as exc:
        print(
            json.dumps(
                {"refused": str(exc) if isinstance(exc, Refusal) else "invalid_input"}
            ),
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
