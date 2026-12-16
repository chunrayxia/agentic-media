# Agentic Media

Agentic Media explores how readers can question a book, follow an argument back to its source, and examine competing interpretations. The first component is the **Agentic Media Ontology (AMO)**. Media agents for Dr. Chun Xia’s book on Techno-anthropology are planned.

## Agentic Media Ontology (AMO)

**Specification by Dr. Chun Xia**

**v0.1.0 · Discussion draft · 15 December 2026**

[English specification](docs/AMO_Open_Technical_Spec_v0.1.en.md) · [阅读中文技术规范](docs/AMO_Open_Technical_Spec_v0.1.md) · [Explore the example](examples/atom-productivity.jsonld) · [Contribute](CONTRIBUTING.md) · [Licenses](LICENSE.md)

AMO gives a claim a stable identity so readers can trace its meaning, scope and sources across articles, models and media. A **ThoughtAtom** carries one central claim. A **MediaUnit** can bring several atoms together in a story or lesson.

AMO 将一个中心命题、适用条件、论据、反例和来源组织成可引用的思想原子。读者可以追溯一次回答依据了哪些命题，也可以检查模型在改写时是否遗漏了关键限定。

## Why a qualification matters

Suppose a team finishes its work in half the time. Does everyone get the afternoon off?

**A027** says that productivity gains do *not necessarily* increase discretionary time. A manager might assign more work. **A028** describes when people could gain free time, depending on working hours and how the gains are shared. Dropping that qualification could turn a conditional argument into the claim that productivity *never* creates free time.

```mermaid
flowchart LR
  A28["A028 · Possible gain in free time"] -->|qualifies| A27["A027 · No guarantee of free time"]
  A27 -->|central claim| C["C027 · Interpretation"]
  C -->|supported by| S["Higher workload targets"]
  C -->|challenged by| Q["Shorter working hours"]
  S --> D["Draft §6"]
  Q --> D
```

[Section 6](docs/AMO_Open_Technical_Spec_v0.1.md) supplies the argument and qualification. The example records both as draft interpretations. The source identifies the passage where the argument appears. Independent empirical verification remains open.

## Run the example

From the repository root with Python 3.12, run these commands in a virtual environment.

```sh
python -m pip install -r requirements.txt
python scripts/check_graph.py
python -m unittest discover -s tests -v
```

Expect `Conforms: True`, followed by the claim, qualification and rationale in Chinese. The [SPARQL query](queries/qualifications.rq) follows the relationship from the qualifying atom to the claim it limits. No model credentials are needed.

## What is included

- The [Chinese original](docs/AMO_Open_Technical_Spec_v0.1.md) and [English translation](docs/AMO_Open_Technical_Spec_v0.1.en.md) share the same section numbering and license.
- The [OWL vocabulary](ontology/amo.ttl), [SHACL constraints](shapes/amo-shapes.ttl) and [JSON-LD example](examples/atom-productivity.jsonld) are a new demonstration derived from sections 3–6. The vocabulary names outside the excerpt, A028 wording and relationship record are provisional. All example.org identifiers are illustrative.
- The [tests](tests/test_portability.py) check graph preservation through Turtle and JSON-LD, relationship direction, draft status and rejection of malformed records.

The demo covers part of section 15. Structural validation cannot determine whether a claim is true. Cross-model performance and hallucination reduction remain research questions.

## Licenses

The specification, documentation and original example data use **CC BY 4.0**. The ontology, shapes, queries and software use **Apache 2.0**. See [license scope and attribution](LICENSE.md).

## Review priorities

Compare the demo with the draft, suggest more precise scope notes, or propose an example where changing the audience risks changing the claim. Please include an example of wording that would go too far.
