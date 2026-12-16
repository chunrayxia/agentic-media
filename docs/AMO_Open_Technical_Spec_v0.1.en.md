# Agentic Media Ontology (AMO)
## An open, model-independent framework for knowledge engineering based on thought atoms

**Dr. Chun Xia** · English translation of the [Chinese original](AMO_Open_Technical_Spec_v0.1.md)

**Public technical specification draft · Version 0.1.0 · 15 December 2026**

**Origins.** This work grew out of efforts to represent and communicate the ideas behind Renaissance 2.0, Humanity AI and Agentic Media.

**Status.** Discussion Draft / Request for Comments. Further community review and experimental validation are needed before this draft can become a formal standard.

**Licensing.** CC BY 4.0 covers this specification, project documentation and original example data. Apache 2.0 covers the ontology, SHACL shapes, queries and software. See [license scope](../LICENSE.md).

---

## Abstract

Agentic Media goes beyond splitting long texts into chunks for a large language model (LLM) to rewrite. It organizes ideas into portable knowledge units with distinct identities, precise definitions, explicit scope, argumentative relationships, sources, counterexamples and versions. People and different AI models can then retrieve, explain, combine, debate and present these units to individual readers while respecting constraints that others can trace and inspect.

This specification proposes the **Agentic Media Ontology (AMO)**, a knowledge engineering framework for representing ideas using open W3C semantic technologies. RDF 1.1, OWL 2 and SKOS provide the semantic foundation. JSON-LD 1.1 and Turtle support representation and exchange. PROV-O records provenance and evolution. SHACL validates structure. An independently replaceable LLM adapter handles natural language presentation. RDF 1.2 and SHACL 1.2 were still moving through the W3C standards process at the time of this draft, so baseline compatibility does not require them.

AMO addresses two measurable engineering questions. First, can constraints on structure, context and evidence reduce fabricated or misapplied citations, unwarranted generalizations and the presentation of an author's views as facts? Second, can knowledge assets move across models, cloud providers and vector indexes, including to low-cost cloud models and personal local models, while preserving claims, boundaries, citations and answer quality as consistently as possible?

**An ontology cannot guarantee that a claim is true. Switching models does not guarantee equivalent answers.** AMO specifies a contract for exchanging, reviewing and tracing knowledge. Public benchmarks must establish how well it works.

**Keywords** · Ontology, thought atom, RDF, OWL, SKOS, PROV-O, SHACL, model portability, knowledge sovereignty, Agentic Media, Humanity AI.

## 1. From knowledge engineering in the 2000s to generative AI

In the late 2000s, the Semantic Web, ontologies and the vision often called “Web 3.0” sought to give computers the ability to process concepts and meaning alongside searching for strings. Machine-readable vocabularies and relationships were central to that vision. The later blockchain-centered Web3 movement has a different history.

Knowledge engineering already had powerful formal languages. Its bottlenecks were the costs of acquiring knowledge, annotating it by hand, negotiating ontologies across disciplines, keeping them current and controlling quality. Manual construction often lagged behind changes in knowledge. Institutions and fields also disagreed about terminology, perspective and authority. OWL, RDF and SKOS retain long-term value despite these difficulties.

LLMs offer new ways to automate this work. They can extract candidate concepts and claims from articles, reports, interviews and conversations, identify possible relationships, examples and ambiguities, and explain them to different audiences. They can also invent citations, confuse personal experience with objective fact and extend claims beyond their original context. The proposed approach combines **model-assisted extraction, open ontology constraints, verifiable evidence and human governance**.

In the long-running Renaissance 2.0 writing project, the earliest set of roughly 50 “thought atoms” consisted of chapter-level units designed for reading and listening. Later articles could be broken down into many more claims that could be recombined. This suggested modeling a story that people can follow separately from the smallest claim a machine can inspect, while preserving the connection between them.

## 2. Design goals, non-goals and core principles

### 2.1 Two primary goals

**G1. Improve accuracy and traceability.** Map substantive assertions in answers to reviewed Claim and Evidence records wherever possible. Supply sources, counterevidence, conditions of applicability, attribution and versions. Express uncertainty or decline to give a definitive answer when support is inadequate.

**G2. Enable vendor-neutral migration.** Represent the logical identity, semantic relationships, provenance and rights of knowledge in open formats. Vector embeddings, prompts, model routing and runtime caches are derived assets that can be regenerated. None should be the sole source of truth.

### 2.2 Additional goals

Support multiple languages, different reading levels, storytelling, question answering, voice and offline knowledge bases. Enable continuous revision, auditing and open collaboration. Allow authors to recombine thought atoms into articles, courses, podcasts, question-and-answer exchanges and research maps.

### 2.3 Non-goals

AMO does not promise to prove the truth of original philosophical ideas, ethical judgments, meditation experiences or social predictions automatically. It does not seek to replace scholarly debate with a single body of knowledge, reduce all natural language meaning to precise first-order logic, treat vector similarity as proof or assume that any commercial LLM API will remain available indefinitely.

### 2.4 Nine design principles

**P1. Separate knowledge assets from generative models.** The ontology and reviewed instance data together form the sole authoritative knowledge base. Model output does not automatically enter it.

**P2. Distinguish a claim from its justification.** Claim, Evidence, Source, Interpretation and Counterexample are distinct entities.

**P3. Make the limits of a claim explicit.** Rewriting a conditional statement as an absolute one carries substantial risk.

**P4. Prioritize sources and make citations checkable.** Important assertions should point to the original passage, paragraph, page or timestamp. A website home page alone is insufficient.

**P5. Distinguish views from facts.** Label empirical facts, interpretive frameworks, ethical prescriptions, predictive hypotheses, first-person experiences, analogies and definitions separately.

**P6. Preserve counterexamples and dissent as knowledge assets.** Once public, challenges and unresolved disagreements must remain visible even when they complicate an answer.

**P7. Machines may propose. People govern.** Machines extract material and validate formats. Authors and reviewers confirm meaning, evidence and consequential relationships.

**P8. Keep private data private even when the structure is open.** The ontology and separately licensed knowledge may be public. User profiles, personal conversations and material with unclear permissions must remain private by default.

**P9. Personalize the presentation while preserving the central claim.** Versions for children, engineers and scholars may use different language and examples. They must never silently change the conditions under which the claim is true, its source or its scope.

## 3. A layered knowledge model from atoms to stories

### 3.1 Four layers

1. **Concept.** An idea with an identity, definition, synonyms and semantic links. Examples include “mental and emotional labor,” “productivity ratchet,” “time sovereignty,” “black-collar worker” and “personal agent.” A concept alone makes no complete assertion about the world.
2. **Claim.** A statement that can be understood, challenged, supported or falsified in a specified context. For example, “Higher labor productivity does not necessarily give people more time to use as they choose.” This is the machine-checkable core of an atom.
3. **ThoughtAtom.** The smallest knowledge object that packages a central Claim with its concepts, conditions, arguments, counterexamples, author, sources, status and version for persistent citation. Each ThoughtAtom must have exactly one central Claim. A topic can comprise multiple ThoughtAtoms.
4. **MediaUnit.** A narrative or teaching unit for a particular audience. It combines several ThoughtAtoms with stories, openings, analogies, arguments, questions and exercises. It can range from a 30-second video to a story chapter of about 2,800–3,600 Chinese characters. It is distinct from a single-claim atom.

This preserves the earlier communication design in which each thought atom corresponded to a story, a question and an argument. Machine checks can begin with one claim without forcing several paragraphs into a single logical object.

### 3.2 Core ontology classes

| Class | Role | Typical information |
|---|---|---|
| `amo:Concept` (reuse `skos:Concept` in implementations) | Shared meanings and classification | Definition, synonyms, broader and related concepts, multilingual labels |
| `amo:ThoughtAtom` | Citable unit of knowledge | Persistent ID, central claim, concepts, status, version |
| `amo:Claim` | A single assertion | Text, kind, scope, time and place, qualifications |
| `amo:Evidence` | Material supporting or challenging a claim | Evidence text, type, locator, reliability notes |
| `amo:Source` | Traceable original material | Author, title, URI, publication date, locator, license |
| `amo:RelationAssertion` | A contestable and reviewable semantic relationship between atoms | Subject, predicate, object, rationale, review status |
| `amo:MediaUnit` | A unit for reading or playback | Atoms used, audience, difficulty, media type |
| `amo:AudienceProfile` | Optional, protected reader preferences | Background, progress in understanding, preferences, scope of consent |
| `amo:ReviewActivity` (extension) | Human or machine editing and review | Proposal, review, decision, version differences, timestamp |

Core v0.1 implementations must support the first seven classes and their constraints. AudienceProfile and ReviewActivity may be separate extensions. See the reference implementation for [example data](../examples/atom-productivity.jsonld) and the [ontology](../ontology/amo.ttl).

### 3.3 Claim kinds (required)

| Kind | Example | Presentation rule |
|---|---|---|
| `Empirical` | A study reports a particular result | Give a verifiable source and the scope of the measurement or study. |
| `Interpretive` | The productivity ratchet as an explanation of organizational behavior | State its theoretical status, conditions and competing explanations. |
| `Normative` | “Technology should serve human well-being.” | Identify the value judgment and keep it distinct from empirical findings. |
| `Hypothetical` | “Some services involving mental and emotional labor may eventually be exchanged without money.” | Identify the prediction as unverified and state its conditions. |
| `Experiential` | An author's report of a bodily sensation during meditation | Attribute the experience to the person reporting it. Do not generalize it into a universal law of physics. |
| `Analogical` | “Meditation upgrades the human operating system.” | Identify the teaching analogy and distinguish it from an engineering measurement. |
| `Definitional` | “A black-collar worker exercises judgment and oversight over AI power.” | Cite the source and version of the definition. Allow definitions from different schools of thought to coexist. |

These distinctions are especially important in writing that spans philosophy, spiritual practice and the social sciences. A single story can contain several kinds of claims. A confidence score for the story as a whole cannot replace individual classification.

### 3.4 Semantic relationships

The initial vocabulary defines a small set of core relationships.

- `Supports` — A provides an argument for B without necessarily entailing B.
- `Challenges` — A questions B's reasoning, conditions or conclusion. The two need not formally contradict each other.
- `Qualifies` — A narrows or clarifies the scope of B.
- `Extends` — A builds a broader argument on B.
- `DependsOn` — Understanding or justifying A requires addressing B first.
- `Illustrates` — A provides an intuitive example of B.
- `AnalogousTo` — A resembles B along specified dimensions. This implies neither equivalence nor causality.

Every important relationship must be represented as a `RelationAssertion` with a source, explanation and review status. A bare `A → supports → B` edge is insufficient. The first version should avoid declaring support, challenge or extension transitive. If A supports B and B supports C, A need not support C. Avoid using `owl:sameAs` by default for similar but distinct concepts. Prefer `skos:closeMatch` for approximate mappings across ontologies.

### 3.5 Scope

Important claims must have at least one scope note. Cover relevant populations or objects, time, region, social institutions, assumptions and exclusions as applicable. Writing “usually” alone does not satisfy this requirement. Complex cases may gradually introduce a machine-readable `Context` with fields such as `population`, `jurisdiction`, `temporalCoverage`, `assumptions` and `exclusions`. The first version retains a human-readable `scopeNote` and treats structured semantic constraints as an extension.

## 4. Open standards and interoperability

AMO defines a small domain vocabulary on established semantic technologies.

| Layer | Standards or technologies | Status and purpose |
|---|---|---|
| Graph data abstraction | RDF 1.1 | Stable foundation for subject–predicate–object triples, named graphs and datasets |
| Ontology semantics | OWL 2 / RDFS | Classes, properties, definitions and limited semantic inference |
| Concept systems | SKOS | Multilingual terms, broader and narrower concepts, associations and mappings |
| Exchange formats | JSON-LD 1.1 / Turtle / N-Quads | Familiar JSON tooling, portable graph exchange, preservation of separate graphs and versions |
| Provenance and attribution | PROV-O, Dublin Core Terms | Who proposed something, how it was derived, when it changed and whom to credit |
| Validation | SHACL Core 1.0 | Structure, cardinality, controlled vocabularies and basic datatype constraints |
| Queries | SPARQL 1.1 | A common query contract across interchangeable graph stores |
| Catalogs and versions | DCAT 3 (optional) | Dataset releases, versions and distribution formats |
| Content rights | SPDX identifiers, Creative Commons licenses, optional ODRL | Machine-readable license information and more complex reuse conditions |

As of 15 December 2026, RDF 1.2 was a Candidate Recommendation Draft and SHACL 1.2 Core was a Working Draft. Designs should accommodate these developments without requiring syntax that lacks widespread implementation support in the first release. RDF 1.2 triple terms help express statement-level metadata. The first AMO draft uses `RelationAssertion` and PROV-O for this purpose so implementations can work with RDF 1.1.

**The division of responsibilities matters.** OWL supports semantic modeling and reasoning under the open-world assumption. SHACL checks whether an atom lacks required fields. SHACL can detect a missing source but cannot establish its authenticity. OWL can derive logical consequences from declared relationships but cannot independently assess a historical interpretation or an empirical report.

## 5. Identity, versioning and release formats

### 5.1 Persistent identity

Production deployments must use HTTPS IRIs under project control. The following are examples.

```text
https://knowledge.example.net/amo/id/atom/A027
https://knowledge.example.net/amo/id/claim/C027
https://knowledge.example.net/amo/id/concept/time-sovereignty
https://knowledge.example.net/amo/id/source/S015
```

These illustrative domains do not identify existing services. The reference code uses `https://example.org/amo/`. Replace it throughout with a real persistent namespace before release. Persistent IDs should exclude model names, embedding versions and database auto-increment IDs. Renaming a concept need not change its ID. An incompatible change in meaning should receive a new ID linked to the old one by a migration relationship.

### 5.2 Versioning contract

- An atom's **stable identity IRI** identifies the idea across editorial refinements. Each immutable revision has its own revision IRI.
- Dataset releases should record `schemaVersion`, `datasetVersion`, `releasedAt`, a SHA-256 content digest and the versions of vocabulary dependencies.
- Distinguish editorial revisions, additional evidence, changes to qualifications and changes to the central claim. A change to the central claim should normally receive a new ID to preserve the meaning of existing citations.
- Never overwrite older revisions in storage. Provide traceable supersedes / wasRevisionOf links, differences and reasons.
- It should be possible to reconstruct which dataset and atom versions informed a reader's explanation.

### 5.3 Storage and exchange

Use Git to manage authoritative versions, JSON-LD and Turtle for standard readable exports, and N-Quads for named graphs and snapshots of different sources and releases. Physical storage may use Postgres, an RDF graph store, object storage, OpenAI or other vector indexes. No proprietary database should be the only route for exporting knowledge.

A minimum public release package should include the ontology in Turtle, SHACL shapes, JSON-LD data, an addressable source catalog with provenance pointers, a version manifest, open license metadata, sample queries, validation scripts and compatibility tests.

## 6. Worked example of normalization — the productivity ratchet

Suppose the central claim of atom A027 is the following.

> Higher labor productivity does not necessarily give people more time to use as they choose.

The claim is `Interpretive`. It has no standing as an experimentally established universal statistical law. Its scope covers situations in which institutions, organizational performance measures and the distribution of gains may affect how efficiency gains translate into outcomes.

One supporting argument is that organizations may raise workload targets when efficiency improves. A qualification challenges an overbroad reading. Under some working-time rules and arrangements for sharing gains, greater efficiency may also increase leisure. The system should retain this qualification because “does not necessarily” leaves open a possibility that “never” would rule out.

The [machine-readable example](../examples/atom-productivity.jsonld) includes two ThoughtAtoms (A027 and A028), a reviewable `Qualifies` relationship, provenance and material both supporting and challenging the claim. The excerpt below shows one Claim with the text and language tags translated into English. The linked data file retains the Chinese wording.

```json
{
  "@id": "id:claim/C027",
  "@type": "amo:Claim",
  "amo:claimText": {"@value": "Higher labor productivity does not necessarily give people more time to use as they choose.", "@language": "en"},
  "amo:claimKind": {"@id": "amo:Interpretive"},
  "amo:scopeNote": {"@value": "This does not assert that leisure time decreases in every organization.", "@language": "en"},
  "amo:supportedBy": {"@id": "id:evidence/argument-001"},
  "amo:challengedBy": {"@id": "id:evidence/qualification-001"}
}
```

This fragment illustrates the object structure. Parsing it independently requires the JSON-LD `@context` from the example file. A complete record also needs the Source, Evidence and ThoughtAtom objects. The demonstration source has no independent external verification. The atoms therefore carry **Draft** status and must never be presented to users as verified facts.

## 7. Knowledge creation and governance workflow

**Step 1 — Source ingestion.** Accept original texts, PDFs, audio transcripts, interviews or research materials. Record the author, date, URI, passage location, copyright and integrity digest. Preserve the original content to prevent distortion when splitting it again.

**Step 2 — Candidate extraction.** Use an LLM to propose concepts, claims, premises, evidence, examples, counterexamples and connections. Each candidate should point to a traceable source passage. The model must never invent missing information.

**Step 3 — Atomization.** Split a candidate containing multiple assertions into separate atoms. Propose a `claimKind`, scope and relationships for each. Leave ambiguous points as questions for the author.

**Step 4 — Normalization.** Map synonyms to SKOS concepts. Check IDs, semantic duplication, near-synonyms, potential conflicts and cycles. Never merge ideas automatically on vector similarity alone.

**Step 5 — Validation.** Begin with JSON Schema or basic JSON-LD parsing, then parse RDF, apply SHACL Core constraints and check relationship types, provenance, copyright and version rules. Optionally perform OWL reasoning and consistency checks.

**Step 6 — Human review.** Authors or reviewers confirm the central idea, context, attribution and nature of the evidence. Important relationships must be explainable. Preserve review comments as traceable records.

**Step 7 — Publication.** Save approved versions immutably. Generate machine-readable knowledge packages and human-readable pages. Derive vector indexes and caches. Generate a manifest with a signature or hashes.

**Step 8 — Feedback and evolution.** Readers can submit objections and new material for research and review. Machines may propose revisions but must never change the canonical corpus automatically. Older citations must remain accessible after updates.

The proposed lifecycle is `Draft → Reviewed → Published`. A record with a clear problem may enter `Disputed`. Use `Deprecated` to mark older material and point to its successor. Record the actor, time and reason for every status change.

## 8. Ontology-grounded generation at runtime

Separate deterministic processing of structured requests from language generation by the LLM.

```text
Reader question + optional reader profile
           ↓
Identify intent and question type, check safety and permissions
           ↓
Find Concept / Claim / ThoughtAtom (terms, graph queries, full text, vectors)
           ↓
Retrieve Source, Evidence, Counterevidence, Scope, Revision
           ↓
Check structural constraints and evidence sufficiency
           ↓
Create an Answer Plan (which atoms to use and which conclusions are allowed)
           ↓
Model Adapter → any compatible cloud or local model
           ↓
Verify key assertions individually, check citations and scope
           ↓
Text / voice / course / article
```

### 8.1 Model boundary

Give the LLM only a small `EvidenceBundle` for the current request. Include the atom ID, version, central claim, scope, evidence excerpts, counterexamples, attribution and source locators. Keep the full knowledge graph out of the prompt. Define common JSON schemas for `AnswerPlan` and `AnswerResult` so implementations can switch vendor SDKs.

### 8.2 Generation rules

- Each core knowledge assertion in an answer must identify its atom ID. Important citations must correspond to actual source locators.
- For `claimKind=Normative`, say “the author advocates.” For `Experiential`, say “the author reports a personal experience.” For `Hypothetical`, say “the author raises a possibility.”
- Include counterevidence and qualifications when retrieved. Broad statements must never obscure limits on applicability.
- Never fabricate quotations, page numbers, DOIs, study years or personal attributions.
- When evidence for a factual question is inadequate, state that the knowledge base lacks sufficient information. With the user's permission, external search may be used. Clearly distinguish external facts from the original corpus.
- Adaptations for readers may change only examples, length, terminology and narrative order. They must never silently alter the central claim.

### 8.3 Answer traceability

Each generation should retain a machine-readable `AnswerTrace` with the request ID, knowledge package version, atom IDs, model identifier, retrieval method, citation locators, verification results and optional budget expenditure. Keep private data and user profiles strictly separate from the public corpus and follow retention and deletion policies.

## 9. Combining graph, text and vector retrieval

Ontologies and semantic retrieval serve complementary purposes. Retrieval-augmented generation (RAG) still needs a structured representation of facts. Three parallel retrieval methods are recommended.

**Symbolic retrieval** uses concepts, claim kinds, scope and RelationAssertion records to find premises, dependencies, counterexamples, synonyms and chains of reasoning.

**Lexical retrieval** uses BM25 or full-text indexes to find people's names, proper nouns, articles, specific terms and source passages.

**Semantic retrieval** uses embeddings and vector search to find relevant passages and questions expressed in different words. A vector match suggests possible relevance. It cannot establish that a claim has support.

Filter by scope and access rights first. Retrieve multiple candidates and rerank them by relationships, provenance and evidence quality. Storing everything in a single vector database makes knowledge quality difficult to audit and semantic relationships difficult to migrate. A graph-only system that excludes unstructured text loses much of the richness of narrative and expression.

## 10. Model migration and low-cost operation

### 10.1 Which assets should be portable?

| Asset | Direct portability | Notes |
|---|---|---|
| Ontology, shapes, claims, sources and relationships | Required by the specification | RDF / JSON-LD / TTL / N-Quads |
| Original texts and citation locators | Should be portable where rights permit | Preserve the original text and content hash |
| User profiles and conversations | Export or delete with user authorization | Separate from the public semantic graph |
| Vector embeddings | Cross-model compatibility is optional | Usually regenerate with the new embedding model |
| Vendor prompts and tool-call formats | Compatibility is not guaranteed | The Model Adapter translates them |
| KV caches, hidden states and private model memory | Cannot be treated as universal assets | Must never be the sole means of preserving knowledge |

### 10.2 Model-independent interfaces

An implementation should abstract at least four interfaces — `KnowledgeStore.query`, `EvidenceResolver.resolve`, `ModelAdapter.generate` and `AnswerVerifier.verify`. Higher-level Agentic Media web and voice products must avoid direct dependencies on the vector store structure or memory state of any one model provider.

```text
KnowledgeStore  ←→ RDF/SQL/Graph implementation
EvidenceResolver ←→ file/object/full-text retrieval
ModelAdapter     ←→ flagship LLM / budget LLM / local LLM
AnswerVerifier   ←→ SHACL + citation checks + claim checks
```

### 10.3 Three operating modes

**Research mode.** Use a high-capability model for candidate extraction, modeling structure across chapters, explaining difficult questions and analyzing conflicts. Writes to the canonical graph require independent review.

**Production mode.** Use an inexpensive model for routine questions, rewriting, storytelling and teaching. Escalate to a stronger model only for complex reasoning, conflicting sources, low-confidence evidence or important knowledge updates.

**Local mode.** Use packaged RDF/SQLite data, offline full-text and vector indexes, a local inference engine and a simplified verifier without network access. Model size, language capabilities and hardware constrain what a local system can do. Low cost alone says nothing about parity with leading models.

To control costs, extract and review knowledge once wherever possible and reuse it many times. Limit the number of atoms cited per turn. Cache stable narrative passages by version. Use a small model for initial intent recognition and escalate complex requests as needed. Measure latency, quality and cost per acceptable answer together on a fixed sample. Token prices alone omit memory, equipment, power consumption, quantization quality and maintenance costs in local deployments.

## 11. Separating personal memory from the canonical corpus

AMO distinguishes four kinds of information.

1. **Canonical Knowledge** comprises reviewable, versioned ideas suitable for public distribution. No conversation may change it directly.
2. **Reader Profile** contains information the user authorizes the system to retain, such as age range, prior knowledge, interests, presentation preferences and learning progress. Minimize collection, support deletion and disable sharing by default.
3. **Conversation State** records current goals, previous explanations, unresolved follow-up questions and context. Set a retention period.
4. **Semantic Retrieval Index** is a derived, rebuildable index for locating knowledge and earlier conversations. The underlying knowledge exists independently of it.

For children's education, minimize personal data collection by default, support guardian controls and distinguish educational adaptation from covert profiling of children. Publishing a body of knowledge does not make reading histories public.

## 12. Open publication, copyright and knowledge governance

### 12.1 What to release under open licenses

Recommended public materials include software, the ontology, SHACL shapes, specifications, independently licensable ThoughtAtoms, abstract relationships, examples and benchmark data. Redistribute full articles, audio, images, research papers and interview excerpts only as authorized by law or license. License information must travel with source files and derivative works during migration.

See the [project license policy](../LICENSE.md) for the terms that apply to each component. Third-party materials retain their original licenses. ODRL may express complex conditions of use. The first release need not invent a new rights expression language.

### 12.2 Community contributions

Community pull requests may add sources, correct citations, propose counterexamples, revise concept definitions or introduce atoms. Unreviewed changes must never displace the author's intended meaning. Clearly distinguish the original author's views, community objections, facts from reference materials and automated model suggestions. Allow independent forks and preserve provenance through stable URIs, versions and original attribution.

### 12.3 Governance

Three roles are recommended — proposer, reviewer and release maintainer. Highly controversial claims should receive review by two people. Each major change should have a publicly shareable rationale and a record of the issue discussion. Conclusions can evolve. The essential safeguards are the ability to trace changes and to record dissent within the system.

## 13. Validation and research methods — does AMO reduce hallucinations?

The central claim about effectiveness remains **a hypothesis to test**. Adopting an ontology alone provides no basis for claiming a percentage reduction in hallucinations. The following reproducible three-arm experiment is recommended.

| Group | System |
|---|---|
| A — Baseline | Same model + conventional RAG over chunks of long documents |
| B — Enhanced provenance | Same model + ThoughtAtom + Claim + Source + Evidence |
| C — Full AMO | Same model and components as B + Scope + RelationAssertion + Counterevidence + SHACL / output verification |

Use the same base model, source documents, questions and evaluation criteria, with comparable retrieval budgets. Run separate migration experiments across models and local deployments to distinguish differences in model capability from the independent contribution of the ontology.

Build a set of at least 100 expert-reviewed questions. Cover factual sources, attribution, applicability, counterexamples, cross-domain analogies, distinctions between first-person experience and scientific claims, long reasoning chains, unanswerable questions, adaptations for children and migration across models. The principal measures follow.

- **Attribution accuracy** measures how reliably the model distinguishes authorial views, external evidence, first-person experience and scholarly consensus.
- **Unsupported-claim rate** measures the proportion of assertions that lack sufficient evidence or rely on incorrect citations.
- **Scope violation rate** measures how often an answer generalizes beyond the source claim's boundaries.
- **Citation precision and locator validity** assess whether cited materials exist, support the adjacent assertion and point to the correct location.
- **Counterevidence recall** assesses whether the system identifies and fairly presents key contrary evidence on disputed questions.
- **Semantic fidelity** assesses whether rewriting or switching models preserves the substantive meaning of claims.
- **Portability pass rate** measures how often the ontology, claims, relationships, permissions and provenance survive export and import intact.
- **Qualified-answer cost** accounts for total cost, latency and maintenance cost per answer that meets the quality threshold.

Reports should disclose failure cases, sample questions, evaluation protocols and statistical uncertainty. Report hallucination metrics alongside refusal rates. Otherwise, a system could make accuracy look better simply by declining every question.

## 14. Minimum viable implementation with Codex

**Phase 0 — Freeze the vocabulary.** The first verifiable deliverable defines seven core object classes, seven claim kinds, seven relationship types, a persistent ID strategy and basic SHACL rules. Publish the ontology version as an interface contract.

**Phase 1 — Curate a seed corpus.** Extract around 20 human-reviewed central claims from existing Renaissance 2.0, Humanity AI and Agentic Media texts. Keep these distinct from the earlier set of roughly 50 chapter-level narrative units. Collect counterevidence, scope limits and source locators.

**Phase 2 — Schema and continuous integration.** Implement a reproducible pipeline from JSON-LD through RDF and SHACL to a publication manifest. Review every central claim change through a Git pull request.

**Phase 3 — One question, three models.** Have a high-capability model, a low-cost model and a local model answer the same question from the same evidence bundle. Check atom citations and fidelity to the ideas. Measure the cost of answers meeting the quality threshold.

**Phase 4 — Reader interface.** Offer four options — “Explain to an engineer,” “Explain to a 15-year-old,” “Explain to a parent” and “Ask about evidence and counterexamples.” Validate the text experience before integrating voice and payments.

**Phase 5 — Open research release.** Publish the specification, benchmarks, examples, results, rights information and community contribution guidelines. Enable independent third parties to implement compatible imports and run locally.

The first version can proceed without building a large commercial knowledge graph product, deploying a dedicated graph database or training a foundation model. The key engineering test is whether **a precisely expressed idea retains its recognizable meaning and supporting grounds when the model, audience or medium changes**.

## 15. Compatibility and acceptance criteria

An implementation claiming AMO v0.1 compatibility must meet at least the following requirements.

1. Parse and export RDF 1.1–compatible JSON-LD and Turtle. Exports must preserve more than embeddings alone.
2. Give each ThoughtAtom a persistent ID, exactly one central Claim, at least one Concept, a revision number and a status.
3. Give every Claim a kind, central text, scope and source link.
4. Support precise source locations through Evidence and Source records and identify challenging material. Keep demonstration data separate from verified data.
5. Support storing important relationships as RelationAssertion records with explanations and review status.
6. Never silently mark data as `Published` after SHACL validation fails.
7. Preserve the set of key semantic triples through at least one round trip across stores, such as JSON-LD → RDF Turtle → JSON-LD or an equivalent RDF graph.
8. Ensure that switching models neither automatically changes the canonical corpus nor invalidates old IDs.
9. For generated text, record at least the atoms, versions and evidence locators used in a machine-readable trace so citation errors can be audited.
10. Separate public material from personal or restricted material in both permissions and distribution paths.

A system that simply uses an LLM to summarize text and stores the summaries in a vector database, without claim classification, source constraints, verifiable relationships or standard exports, should not describe itself as a complete AMO implementation.

## 16. Open research questions

How small should a thought atom be to balance engineering precision with the reader's effort to understand it? How can value judgments and philosophical claims represent competing premises without creating false logical certainty? How much human review should semantic mappings between schools of thought receive? When an author revises a position, should explanations given to readers of earlier editions update automatically? How can long-term personalized learning be evaluated while protecting privacy? What evidence bundles and simplified ontologies do open-source models running offline need for different Chinese-language semantic tasks? These questions could form a public research agenda for the community.

## 17. Conclusion

The early Semantic Web aimed to make knowledge understandable to machines. The high cost of producing structured knowledge by hand limited that ambition. LLMs have reduced the cost of moving between natural language and formal knowledge. They have also introduced a risk. Fluent prose can easily conceal missing sources, unclear boundaries and a lack of factual support.

Agentic Media Ontology gives these technologies complementary roles. LLMs handle labor-intensive language tasks. Open knowledge engineering preserves the identity, constraints, evidence and history of ideas. Triples are a means to help ideas retain their meaning as people recombine, rewrite, narrate, teach and migrate them.

**Our guiding principle is that the people who contribute and use knowledge should control it. Knowledge should never be locked inside one model's parameters, one company's API or one database. Machines can change again and again while people continue to recognize, question, inherit and reexpress ideas.**

---

## Standards and references

[1] W3C. *RDF 1.1 Concepts and Abstract Syntax*. Recommendation, 2014. https://www.w3.org/TR/rdf11-concepts/

[2] W3C. *OWL 2 Web Ontology Language Document Overview (Second Edition)*. Recommendation, 2012. https://www.w3.org/TR/owl2-overview/

[3] W3C. *SKOS Simple Knowledge Organization System Reference*. Recommendation, 2009. https://www.w3.org/TR/skos-reference/

[4] W3C. *JSON-LD 1.1*. Recommendation, 2020. https://www.w3.org/TR/json-ld11/

[5] W3C. *PROV-O: The PROV Ontology*. Recommendation, 2013. https://www.w3.org/TR/prov-o/

[6] W3C. *Shapes Constraint Language (SHACL)*. Recommendation, 2017. https://www.w3.org/TR/shacl/

[7] W3C. *SPARQL 1.1 Query Language*. Recommendation, 2013. https://www.w3.org/TR/sparql11-query/

[8] W3C. *Data Catalog Vocabulary (DCAT), Version 3*. Recommendation, 2024. https://www.w3.org/TR/vocab-dcat-3/

[9] W3C. *ODRL Information Model 2.2*. Recommendation, 2018. https://www.w3.org/TR/odrl-model/

[10] W3C. *RDF 1.2 Concepts and Abstract Data Model*. Candidate Recommendation Draft, 2026. https://www.w3.org/TR/rdf12-concepts/

[11] W3C. *SHACL 1.2 Core*. Working Draft, December 2026. https://www.w3.org/TR/shacl-core/

[12] Apache Software Foundation. *Apache License 2.0*. https://apache.org/licenses/LICENSE-2.0.html

[13] Creative Commons. *Attribution 4.0 International (CC BY 4.0)*. https://creativecommons.org/licenses/by/4.0/

---

### Appendix A. Recommended Git directory structure

```text
agentic-media/
  README.md
  docs/AMO_Open_Technical_Spec_v0.1.md
  docs/AMO_Open_Technical_Spec_v0.1.en.md
  ontology/amo.ttl
  shapes/amo-shapes.ttl
  examples/atom-productivity.jsonld
  sources/                 # Only authorized originals or source locators
  atoms/                   # Standardized, human-reviewed knowledge packages
  relations/               # Semantic relationships with supporting rationales
  datasets/                # Machine-readable release snapshots and manifests
  benchmarks/              # Cross-model quality tests
  scripts/check_graph.py
  tests/test_portability.py
  LICENSE.md
```

### Appendix B. Illustrative answer contract (pseudostructure)

```json
{
  "question": "Why might people be busier even as productivity rises?",
  "knowledge_version": "AMO-demo-0.1.0",
  "used_atoms": ["A027@0.1.0"],
  "claims": [
    {
      "text": "Higher productivity does not necessarily give people more control over their time.",
      "type": "interpretation",
      "atom": "A027",
      "scope": "Depends on how work is organized and how efficiency gains are distributed",
      "source_locators": ["DEMO-source-001:section-to-be-verified"]
    }
  ],
  "limitations": ["This example presents the author's argument without external statistical testing."],
  "model": "replaceable-vendor-model-id"
}
```

### Appendix C. Required pre-release checks

- Replace all illustrative `example.org` URIs with persistent URIs under project control.
- Replace demonstration sources with actual source material and reliable locators. Verify every authorship and copyright statement.
- Have the rights holders select the licenses and include formal license files. Distinguish code, text, third-party material and private data.
- Complete RDF parsing, SHACL validation, regression tests and cross-model A/B/C experiments.
- At formal release, check dates, standards status and external technical interfaces for changes.
- Retain the Discussion Draft / v0.1 designation on the first public draft. Avoid claims that a complete product exists or that the technical standard has been scientifically validated.
