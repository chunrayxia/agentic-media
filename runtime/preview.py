"""Handwritten illustrations tied to the original kit. Never sent to a provider."""

from runtime.verifier import references
from scripts.compile_packet import Refusal

RELEASE = "amo-graph-d1158d79f8206e3e76d2d56003b2e7aa8f9dbdbaa26745a4fb457d37f71226b7"
EXAMPLES = {
    "en": {
        "engineer": "Imagine a faster build pipeline. Your team might use the saved time to ship more features. Higher throughput alone tells you little about when you can log off.",
        "parent": "Imagine your child finishes homework early. If the teacher assigns another worksheet, the faster finish may leave no extra time to play.",
        "student": "Suppose you finish a school project in half the time. If your group adds another task, you might still leave school at the same time.",
        "general": "Imagine finishing a task an hour early. Someone could fill that hour with another assignment.",
    },
    "zh-Hans": {
        "engineer": "假设构建流水线提速，团队可能用省下来的时间交付更多功能。吞吐量提高了，你却未必能提前下班。",
        "parent": "假设孩子提前写完作业，老师又多发了一张练习卷。做题快了，孩子却未必有更多时间玩耍。",
        "student": "假设你只花了一半时间就做完小组作业，组员又加了一项任务，你可能还是要到原来的时间才能离开学校。",
        "general": "假设你提前一小时完成了任务，新的任务可能又把这一小时填满。",
    },
}


def preview(packet):
    if packet["corpus_release"] != RELEASE or packet["mode"] != "demo":
        raise Refusal("unsupported_preview")
    lang = packet["request"]["language"]
    example = EXAMPLES[lang][packet["request"]["audience"]]
    if lang == "en":
        text = {
            "A027": "The draft argues that working faster does not guarantee more free time. "
            + example,
            "A028": "In the author’s interpretation, who gets the time savings depends on how work is organized. If the gains shorten working hours instead, people may gain time of their own.",
        }
    else:
        text = {
            "A027": "草案认为，效率提高并不必然增加个人可支配的时间。" + example,
            "A028": "按作者的解释，省下的时间归谁，取决于制度与工作安排。如果效率收益用于缩短工时，个人就可能获得更多自主时间。",
        }
    return {
        "statements": [
            {
                "atom_id": a["atom_id"],
                "claim_kind": a["claim_kind"],
                "source_refs": references(a),
                "text": text[a["atom_id"]],
            }
            for a in packet["knowledge"]
        ]
    }
