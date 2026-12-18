# Agentic Media

Agentic Media explores how readers can question a book, follow an argument back to its source, and examine competing interpretations. The first component is the **Agentic Media Ontology (AMO)**. Try a chapter from Dr. Chun Xia’s Techno-anthropology project.

## Agentic Book · Where does the time go?

**[Download the browser demo (ZIP)](https://raw.githubusercontent.com/chunrayxia/agentic-media/main/book/Agentic-Book.zip)** · [中文说明](README.zh-CN.md) · [Build guide](book/README.md)

Unzip the file and open **Agentic-Book.html** in a browser. Choose General, Engineer, Parent or Student. Select A027 or A028 to inspect the claims, then follow the evidence trail. Switch to Chinese at any time.

[![Agentic Book desktop preview](book/preview.png)](https://raw.githubusercontent.com/chunrayxia/agentic-media/main/book/Agentic-Book.zip)

This one-chapter demo uses prepared passages and local keyword matching. Its evidence is illustrative and the source is simulated. No sign-in, API key or server is required.

## From a question to a traceable answer

[Reader runtime guide](docs/runtime.md) · [Example answer and citations](examples/answer-productivity.json) · [DeepSeek adapter](runtime/deepseek.py) · [Answer Verifier](runtime/verifier.py)

Run the offline preview from the repository root in a Python 3.12 virtual environment.

```sh
python -m pip install -r requirements.txt
python -m runtime --demo --audience engineer "Why am I still busy when I code faster?"
```

The preview uses the real compiler and scripted examples for engineers, parents, students and general readers. Its draft sources are unverified. The separate `--deepseek` mode requires a reviewed public graph, an approval manifest and an API key. It checks source IDs locally and asks DeepSeek to review the proposed answer against the packet before displaying it.

## Try the AMO Compiler

[Quick start and approval rules](docs/compiler.md) · [Sample KnowledgePacket](examples/packet-productivity.json) · [Python source](scripts/compile_packet.py)

From the repository root, use Python 3.12 in a virtual environment. No model credentials are needed.

```sh
python -m pip install -r requirements.txt
python -m scripts.compile_packet --demo --audience engineer "Why am I still busy when I code faster?"
```

The offline prototype retrieves A027, follows the qualification from A028 and packages both claims with evidence and source locators. The example is a draft. Strict mode refuses it unless you explicitly switch to inspection with `--demo`. The reader runtime consumes the compiler’s JSON packet.

## Proposed architecture · AMO v0.2

[English architecture draft](docs/AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md) · [Overview](docs/AMO_v0.2_overview.en.md) · [中文架构草案](docs/AMO_v0.2_Knowledge_Factory_and_Media_Runtime.md)

The discussion draft describes how editors could review claims and how a reader application could use them in answers. It builds on the v0.1 specification and reference kit below. The prototype implements a local compiler and a command-line reader runtime. The hosted services remain proposals.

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
  A28["A028 · Working arrangements matter"] -->|qualifies| A27["A027 · No guarantee of free time"]
  A27 -->|central claim| C["C027 · Interpretation"]
  C -->|supported by| S["Higher workload targets"]
  C -->|challenged by| Q["Shorter working hours"]
  S --> D["Demo source · author-note-001"]
  Q --> D
```

[Section 6](docs/AMO_Open_Technical_Spec_v0.1.md) supplies the argument and qualification. The example records both as draft interpretations. The kit uses a simulated author and a placeholder source locator to demonstrate provenance. Neither claim has independent empirical verification.

## AMO v0.1 Open Reference Kit

[中文使用说明](README.zh-CN.md) · [JSON-LD](examples/atom-productivity.jsonld) · [Turtle](examples/atom-productivity.ttl) · [Migration notes](docs/reference-kit.md)

The kit supplies the example data and vocabulary for this discussion draft. Its namespace differs from the earlier demo. If you wrote queries against the previous version, see the migration notes.

### Run the example

From the repository root with Python 3.12, run these commands in a virtual environment.

```sh
python -m pip install -r requirements.txt
python scripts/check_graph.py
python -m unittest discover -s tests -v
```

Expect `Conforms: True`, a report of 2 atoms and 49 triples, then the claim, qualification and rationale in Chinese. The [SPARQL query](queries/qualifications.rq) follows the relationship from the qualifying atom to the claim it limits. No model credentials are needed. After editing the JSON-LD, run `python scripts/check_graph.py --export` to regenerate the Turtle file.

## What is included

- The [Chinese original](docs/AMO_Open_Technical_Spec_v0.1.md) and [English translation](docs/AMO_Open_Technical_Spec_v0.1.en.md) share the same section numbering and license.
- The [OWL vocabulary](ontology/amo.ttl), [SHACL constraints](shapes/amo-shapes.ttl) and example data implement the reference kit with additional validation for sources, concepts and media units. All example.org identifiers are illustrative.
- The [tests](tests/test_portability.py) check graph preservation through Turtle and JSON-LD, relationship direction, draft status and rejection of malformed records.

The demo covers part of section 15. Structural validation cannot determine whether a claim is true. Cross-model performance and hallucination reduction remain research questions.

## Licenses

The specification, documentation and original example data use **CC BY 4.0**. The ontology, shapes, queries and software use **Apache 2.0**. See [license scope and attribution](LICENSE.md).

## Review priorities

Compare the demo with the draft, suggest more precise scope notes, or propose an example where changing the audience risks changing the claim. Please include an example of wording that would go too far.
