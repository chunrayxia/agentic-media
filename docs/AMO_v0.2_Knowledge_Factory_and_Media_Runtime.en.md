# AMO v0.2 — System architecture for the Knowledge Factory and Agentic Media Runtime

**Dr. Chun Xia** · [中文原文](AMO_v0.2_Knowledge_Factory_and_Media_Runtime.md) · [AMO v0.1 specification](AMO_Open_Technical_Spec_v0.1.en.md) · [CC BY 4.0](../LICENSE.md)

> **Reader’s guide.** This English translation describes a proposed architecture. The repository currently provides a working v0.1 reference kit. Sections 14–15 describe future work. Evaluation and cost targets still require measurement.

**OpenAI-assisted knowledge creation, AMO as a portable intermediate representation, and low-cost generation with DeepSeek**

**Draft date** · 15 December 2026

**Status** · System design for public discussion (RFC / Discussion Draft)

**Dependency** · This architecture extends the AMO v0.1 Open Technical Specification. The v0.1 ontology specification continues to define the semantics.

**Examples** · The thought atoms illustrate the design. Their sources may still need review. Measurements should determine implementation feasibility, cost and quality.

## Abstract

This design divides Agentic Media into two independent systems. The **Knowledge Factory** uses a high-capability large language model (LLM) through the OpenAI API, Codex tooling and human review to turn research in Techno-anthropology into reviewable, versioned AMO knowledge. The **Media Runtime** uses model-independent retrieval, graph traversal and evidence assembly to compile AMO knowledge into a compact, focused Knowledge Packet. Low-cost models such as DeepSeek then generate text, lessons or dialogue that a particular reader can understand. The canonical knowledge base remains independent of model APIs, vector representations, prompts and caches.

**High-value, infrequent knowledge creation can justify substantial expense. Frequent communication should be inexpensive.** Cost savings must never come at the expense of changing an author’s claim, inventing citations or ignoring counterexamples.

## 1. Goals and acceptance requirements

1. **Knowledge accuracy.** Reviewers can audit the central claim, its kind and scope, counterexamples and citations to the original text. The system must distinguish Normative, Interpretive, Experiential and Hypothetical claims from Empirical claims.
2. **Knowledge portability.** The AMO ontology and its instances remain readable, searchable and displayable after leaving the OpenAI API and its hosted vector store. Rebuilding embeddings requires no repeat human review.
3. **Cost allocation.** Extraction, merging and editorial review occur only when writing knowledge. Use a low-cost LLM for routine questions whenever possible. For complex questions or uncertain evidence, escalate to a more capable model or acknowledge uncertainty.
4. **Fidelity of expression.** Adapting language, stories and length for a reader must preserve the conditions under which a Claim is true and the attribution of that Claim.
5. **Local operation.** Public knowledge with appropriate permissions can be exported as JSON-LD, Turtle, SQLite or index snapshots. Introduce offline reading, retrieval and model inference in stages.

**Non-goals.** An ontology alone cannot prove an atomic claim true. AMO does not give DeepSeek the same understanding or reasoning ability as a leading model. Switching models may change the wording of an answer. The first version requires neither a dedicated graph database nor a complex multi-agent system.

## 2. System context and data flow

```mermaid
flowchart TB
    subgraph KF["Knowledge Factory / Editorial work and corpus creation"]
        S["WeChat articles, papers, interviews, talks and personal experience"] --> N["Parse, clean, locate sources and record rights"]
        N --> X["OpenAI structured extraction"]
        X --> L["Link concepts, split atoms and discover relationships"]
        L --> V["Schema, SHACL, provenance and conflict checks"]
        V --> R["Author review and revision"]
        R --> G["Canonical AMO repository in Git"]
    end
    subgraph KM["Portable knowledge infrastructure"]
        G --> E["Exporter / ETL"]
        E --> PG[("PostgreSQL with metadata, relationships, full text and pgvector")]
        E --> DOC[("Local or object storage for sources and evidence locators")]
        E --> PACK["AMO Compiler / Evidence Bundle and Knowledge Packet"]
    end
    subgraph RT["Media Runtime / Reader interaction"]
        U["Web or voice user"] --> P["Intent, permissions and reader context"]
        P --> Q["Hybrid retrieval across concepts, full text, vectors and graphs"]
        PG --> Q
        Q --> PACK
        DOC --> PACK
        PACK --> A["Model Adapter"]
        A --> D["DeepSeek Flash for routine requests"]
        A --> O["More capable model for complex requests"]
        A --> M["Local LLM"]
        D --> C["Answer Verifier"]
        O --> C
        M --> C
        C --> W["Traceable text, lessons or dialogue"]
        W --> U
    end
```

**One-way governance boundary.** The Media Runtime cannot directly modify canonical knowledge. User corrections and generated results may enter only a separate review queue. After publishing a new version, rebuild indexes and caches for that version.

## 3. Four independent sets of assets

| Asset | Authoritative storage | Handling during model migration | Purpose |
|---|---|---|---|
| Source corpus | Git LFS, object storage or an authorized document library | Transfer where permissions allow | Original material and citation anchors |
| Canonical AMO (Concept, Claim, Atom, Evidence, Relation) | JSON-LD, Turtle and SHACL in Git, with a version manifest | **Must be portable** | Authoritative representation of knowledge |
| Runtime projection (SQL, full text, embeddings, caches) | Rebuildable stores such as PostgreSQL with pgvector | Rebuild as needed | Retrieval and performance |
| Application state (reader preferences, history, usage) | Separate protected database | Transfer subject to privacy permissions | Personalization and operations |

**Index ownership matters.** OpenAI File Search offers convenient, high-quality retrieval during corpus creation. A system that needs to switch seamlessly to DeepSeek at runtime must retain an independent index. The default runtime uses PostgreSQL, pgvector and full-text search. The project’s backend retains control over access to original material and the logic used to query it.

## 4. Core AMO semantic objects inherited from v0.1

- `Concept` covers concepts, definitions, synonyms and Chinese–English mappings. Implementations may reuse SKOS.
- `Claim` expresses one proposition with a `claimKind` of Empirical, Interpretive, Normative, Hypothetical, Experiential, Analogical or Definitional.
- `ThoughtAtom` packages one central Claim with sources, conditions, evidence, review status and version.
- `Source` identifies an article, video, interview, paper or other material and a precise location within it.
- `Evidence` links supporting or challenging material to anchors in the original source. An author’s own account cannot serve as independent third-party confirmation.
- `RelationAssertion` records a relationship such as support, qualification, challenge, illustration, dependency or extension, with a rationale and review status. Do not assume logical transitivity.
- `MediaUnit` combines several thought atoms into a narrative that people can read.

### New objects produced during compilation

These objects serve a request and carry no independent authority as facts in the ontology.

- `RetrievalPlan` specifies the question’s intent, related concepts, retrieval limits and filters on knowledge status.
- `KnowledgePacket` contains the claims selected for this conversation, qualifications, evidence and counterexamples, citation locators, permissions and desired output format. It is **the product of AMO compilation at runtime**. It creates no new canonical atom.
- `AnswerPlan` sets out the ideas to explain, their order and scope, and which assertions to avoid.
- `AnswerResult` contains the answer, the atom and source IDs cited for each key assertion, and verification status.

## 5. Knowledge engineering in Techno-anthropology

> **Identifiers.** The `AT-*` IDs here apply only to this architecture discussion. They are separate from the v0.1 reference kit IDs. `AT-028` describes a possible increase in workload targets. The kit’s `A028` concerns institutional and organizational arrangements and is closer in meaning to `AT-029`. Never merge records by number alone. Where the table lists alternative claim kinds, reviewers must select one per Claim before export. The proposed `Motivates` link targets a MediaUnit and cannot be imported directly as a v0.1 relationship between atoms.

Consider the question “Why might people have no more free time even after AI makes them more efficient?” The following candidate knowledge objects await formal review.

| ID | Central claim in brief | Kind | Qualification to preserve |
|---|---|---|---|
| AT-027 | Higher productivity does not necessarily give people more time to use as they choose. | Interpretive | This does not imply that every organization will require overtime. |
| AT-028 | Organizations may turn efficiency gains into higher workload targets. | Hypothetical / Interpretive | This proposed mechanism requires empirical support. |
| AT-029 | Working-time rules and organizational arrangements for sharing gains affect who benefits from efficiency. | Interpretive | Economies and institutions differ. |
| AT-030 | Technology should serve human autonomy and well-being. | Normative | The author is expressing a value judgment, not an objective law. |
| AT-031 | “Mental and emotional labor” emphasizes presence, trust and meaning, among other dimensions. | Definitional | This term belongs to this research framework. The definition alone cannot establish that AI will never perform any comparable behavior. |

Possible links include `AT-028 Supports AT-027`, `AT-029 Qualifies AT-027`, `AT-030 Motivates MediaUnit-001` and `AT-031 Extends AT-030`. Each candidate relationship requires review of its rationale, evidence and direction before publication.

### 5.1 Generating an explanation for an engineer

The reader is a software engineer familiar with throughput, performance metrics and workload, with little background in philosophy.

> Why am I more tired even though AI helps me code faster?

The system first matches `AT-027`, `AT-028` and `AT-029`. It selects examples from performance management and technology organizations and draws an analogy with workload, throughput and service-level agreements (SLAs). Higher system throughput does not guarantee users more free time. A business unit might raise its weekly delivery target. The explanation identifies this as an interpretive framework whose applicability depends on organizational arrangements. It introduces the human-centered values in `AT-030` only when relevant.

### 5.2 Generating an explanation for a parent

The reader is a parent concerned about AI’s impact on education.

The system can draw on `AT-027` and `AT-030` and ask whether children who finish homework faster should receive more exercises. It can tell a story about children moving from solving assigned problems to discovering questions worth asking. The narrative changes while the original claim about productivity and free time stays intact.

### 5.3 Distinguishing experience, advocacy, contemplative practice and analogy

The Techno-anthropology corpus also includes the author’s first-person engineering experience at Sun Microsystems (initially classified as `Experiential` historical testimony), the teaching analogy of the body as hardware and meditation as an operating system upgrade (`Analogical`), the view that “people should return to living as human beings” (`Normative`), and reports of sensations like electrical currents during insight meditation (`Experiential`). DeepSeek must use the `claimKind` and source to frame statements as “the author believes,” “the author experienced” or “the author draws this analogy.” It must never recast these accounts as scientific laws without evidence.

## 6. Standard operating procedures for knowledge engineering

### 6.1 Building the initial corpus

1. **Inventory the materials.** Select published articles, manuscripts, talks, interviews and papers. For each, record a source ID, SHA-256 digest, author, date, permissions and level of public access.
2. **Clean and segment.** Extract body text, headings, figures and tables, visible page numbers and paragraph locations. Preserve context and citation positions in the original.
3. **Extract candidates.** Use a capable OpenAI model with a controlled JSON Schema to extract Claim, Concept, Evidence and Scope. Allow `unknown` and `unresolved_questions`. Never automatically supply proof absent from the source.
4. **Separate compound views.** Create atoms with exactly one central claim each. Record claim kind, scope, version and attribution.
5. **Normalize concepts.** Resolve synonyms, English names and references across documents. Preserve distinctions where meanings overlap only partly. For example, “mental and emotional labor” (心力劳动) differs from “psychological labor” (心理劳动).
6. **Propose relationships.** Create candidate `RelationAssertion` records. Supply a rationale and locator for every supporting, qualifying or challenging link. Vector similarity must never determine logical relationships automatically.
7. **Cross-check.** Ask another model, or the same model in a separate task, whether the claim has been strengthened, whether the source supports the inference and whether counterexamples were overlooked. Check high-risk factual statements against the original.
8. **Validate programmatically.** Check JSON Schema, parse RDF, validate SHACL, check URI and evidence anchor integrity, verify quotation rights and report concept conflicts and cycles.
9. **Obtain author review.** Review original concepts and central relationships first, then spot-check examples and facts. Unconfirmed material remains in `Draft` status and cannot be published as verified knowledge.
10. **Publish a version.** Write JSON-LD, Turtle, a source manifest, SHA-256 digests and change notes under `published/v0.x.y/`. Generate SQLite or PostgreSQL projections, full-text indexes, embeddings and test sets from the export.

**Suggested review interface.** Show source evidence and atom JSON side by side, with a relationship graph on the right. Offer actions to confirm, split into two atoms, narrow the scope, reclassify as the author’s position or return for investigation. Record the reason for each decision.

### 6.2 Updating the corpus with each new article

```
new_article.md
  -> source ledger
  -> candidate atoms
  -> similarity + graph neighborhood check
  -> new / extends / qualifies / contradicts existing
  -> reviewer queue
  -> SHACL + CI
  -> signed version release
  -> incremental index rebuild + cache invalidation
```

When a Claim changes, follow `RelationAssertion` links to identify affected atoms and published MediaUnits. Mark the old version as deprecated, retain its history and regenerate affected caches. Silently overwriting a version would break citations in older articles.

### 6.3 Matching model capabilities to tasks

| Operation | Recommended approach | Automatic publication |
|---|---|---|
| OCR, cleaning and indexing | Prefer tools and small models | Only after structural validation |
| Candidate claim extraction | High-capability OpenAI model with structured output | No |
| Ambiguity across schools of thought or conflicts across chapters | High-capability model plus human review | No |
| SHACL and citation checks | Deterministic programs | May serve as publication gates |
| Routine question answering and rewriting | DeepSeek Flash | Generate only, with no corpus writes |
| Complex debate or in-depth research | Route to a stronger model | Corpus writes remain prohibited |

## 7. How the AMO Compiler reduces dependence on model capabilities

The backend performs four operations to give the model a focused packet without embedding an entire RDF file in its prompt.

1. **Locate.** Map the reader’s question to `Concept -> ThoughtAtom -> Claim`. Retrieve candidates through full-text search, vector search and the relationship graph.
2. **Constrain.** Select only `Published` knowledge within the reader’s permissions. Attach `claimKind`, scope, counterevidence and source locators.
3. **Plan.** Choose the order of ideas, examples and depth of explanation according to the reader’s background and goals. Use rules to signal insufficient knowledge when needed.
4. **Package.** Assemble a small JSON `KnowledgePacket` for any ModelAdapter. The frontend must never pass the full AMO documents directly to the model.

### 7.1 Example KnowledgePacket for an LLM

> **Negative test.** This JSON tests the publication gate. The source is unverified and cannot substantiate a verified answer. The example request and its language setting have been translated into English.

```json
{
  "schema_version": "amo-packet-0.2",
  "corpus_release": "anthropology-2026.12.15-r1",
  "request": {
    "question": "AI helps me code faster. Why am I still so busy?",
    "audience": "software_engineer",
    "length": "short",
    "language": "en"
  },
  "knowledge": [
    {
      "atom_id": "AT-027",
      "claim": "Higher labor productivity does not necessarily give people more time to use as they choose.",
      "claim_kind": "Interpretive",
      "status": "Published",
      "scope": "This does not imply that all organizations will shorten or lengthen working hours.",
      "evidence_refs": ["SRC-001#p12"],
      "qualifiers": ["AT-029"]
    }
  ],
  "generation_rules": [
    "Explain the claim without strengthening it",
    "Attribute author's interpretations",
    "No fabricated citations",
    "State uncertainty if sources are insufficient"
  ],
  "citation_manifest": {
    "SRC-001#p12": {"title": "Example source awaiting confirmation of the original passage", "verified": false}
  }
}
```

The combination of `Published` and `verified: false` deliberately introduces a conflict that a publication gate should catch. **A production compiler must refuse to package claims that require strong evidence as established conclusions when they lack verified sources.** Production packets must exclude this demonstration conflict. An interpretive claim can be explicitly attributed to the author’s analysis without implying empirical confirmation.

### 7.2 AnswerResult contract

> **Illustrative structure.** The following example shows the fields and has not passed verification. Section 7.1 gives only the ID of `AT-029`. The verifier must resolve and check that record and its source before it can confirm that the answer used a verified qualification.

```json
{
  "response_text": "...",
  "used_atoms": ["AT-027", "AT-029"],
  "cited_sources": ["SRC-001#p12"],
  "unsupported_claims": [],
  "uncertainties": ["This explanation may not apply to every company."],
  "model": "deepseek-flash",
  "corpus_release": "anthropology-2026.12.15-r1"
}
```

The verifier cannot take the model’s reported `used_atoms` and `cited_sources` at face value. It must programmatically check the actual assertions in the answer, citation anchors and the manifest of allowed sources. When necessary, perform a second check for semantic entailment or consistency. Remove unverifiable statements, qualify them as views, signal uncertainty or escalate to another model.

## 8. Retrieval design combining graph, full-text and vector search

The minimum viable product (MVP) uses PostgreSQL tables (`concept`, `claim`, `atom`, `evidence`, `source`, `relation_assertion`, `atom_version`, `published_release`), `pgvector` and native PostgreSQL full-text indexes. JSON-LD and Turtle in Git remain the authoritative exports. Store private sources in object storage and approved public material in Git or Git LFS.

Process a query in seven steps.

1. Identify concepts and intent in the user’s words.
2. Find exact terms through full-text or keyword search.
3. Retrieve similar expressions through embedding vectors.
4. Traverse one hop from key atoms along DependsOn, Qualifies, Challenges and Illustrates relationships to keep expansion bounded.
5. Rank results by version, permissions, evidence quality, question requirements and reader background.
6. Apply a budget, initially perhaps 4–8 main atoms and a few source passages. Tune the limits through evaluation.
7. Send the selection to a low-cost model.

**The graph supplies logical context, vectors retrieve candidates and full-text search finds exact terms.** Embedding similarity must never automatically substitute for evidence or concept definitions during retrieval.

## 9. Model adapters and escalation policy

The backend exposes the following interface.

```typescript
interface ModelAdapter {
  generate(packet: KnowledgePacket, options: {
    temperature?: number;
    maxOutputTokens?: number;
    outputFormat?: "text" | "json";
  }): Promise<AnswerResult>;
}
```

Keep the **model request protocol** separate from the **semantic contract for output**. OpenAI can use strict schemas through Structured Outputs. DeepSeek documents JSON Output, but syntactically valid JSON may still violate the schema. The backend must always parse and validate independently. Even APIs with OpenAI-compatible request formats can differ in advanced tool behavior and parameters.

The proposed initial routing policy has four tiers.

- **Tier 0 — Precompiled MediaUnits.** Cache popular short articles and basic concept cards. Serve them without generation or with light rewriting.
- **Tier 1 — DeepSeek Flash.** Handle routine explanations with sufficient evidence, adaptations for children or engineers, and short answers.
- **Tier 2 — Stronger model.** Handle complex interdisciplinary reasoning, conflicting material, sustained multi-turn objections and retries after low-confidence verification failures. Cap the call budget.
- **Tier 3 — Human author or expert review.** Review new research findings, uncertain historical accounts, changes to canonical knowledge and revisions to publication standards.

When the available material cannot support an answer to a key question, the default response should say so. A failed check must never automatically authorize unconstrained generation.

## 10. Migration across providers and to offline environments

Changing an API key addresses only a small part of migration. At least five layers need attention.

1. **Data formats.** Produce JSON-LD, TTL, N-Quads and a source manifest from the canonical export. Verify consistency with standard parsers.
2. **Database projections.** Use import tools to reconstruct SQLite or PostgreSQL tables, text indexes and relationship adjacency lists.
3. **Vector indexes.** **Recompute vectors** when switching embedding models. Their geometric spaces may be incompatible.
4. **LLM adapters.** Translate API formats, model names, system and tool messages, JSON enforcement mechanisms, token limits and streaming interfaces.
5. **Behavior and quality.** Use a fixed test set to check facts, attribution, scope, citations, cost and latency. Full JSON compatibility cannot guarantee equivalent answer quality.

**Suggested offline distribution.** Include `amo.jsonld`, `sources_manifest.json`, `source_extracts/` (authorized excerpts only), `index.sqlite`, optional `embeddings/`, `shapes.ttl`, `release.json` and `LICENSE`. Distribute model weights separately from the knowledge base and deploy each model under its own license.

## 11. Illustrative costs

These figures illustrate a calculation and do not constitute an operating quote. On 15 December 2026, DeepSeek’s official pricing page listed cache-miss input for `deepseek-flash` at $0.30 per million tokens during peak hours and $0.15 off-peak. Output cost $1.20 per million tokens at peak and $0.60 off-peak. Cache hits have separate rates. The 14 December 2026 V4.1 Flash update stated that prices were unchanged. Prices and policies can change at any time. Check official rates again before deployment.

Assume a routine question and answer uses 4,000 input tokens and 800 output tokens, with no input cache hits.

- Peak hours — `4000 / 1e6 * $0.30 + 800 / 1e6 * $1.20 = $0.00216` per request.
- Off-peak hours — `4000 / 1e6 * $0.15 + 800 / 1e6 * $0.60 = $0.00108` per request.
- For 10,000 requests, estimated inference charges are **$21.60 entirely at peak or $10.80 entirely off-peak**.

These figures cover **only the model’s theoretical token charges**. They exclude uploads, preprocessing, embeddings, reranking, databases, servers, retries, review, speech synthesis, payment processing, images and other APIs. In operation, measure total cost per answer that passes quality verification. Raw token prices alone cannot capture that cost.

## 12. Quality evaluation and experimental design

Compare three configurations using the same questions, source material and versions, with model parameters explicitly recorded.

- **Baseline A** — DeepSeek with conventional retrieval-augmented generation (RAG) over the original articles.
- **Treatment B** — DeepSeek with the AMO Compiler and KnowledgePacket.
- **Reference C** — A high-capability OpenAI model with the AMO Compiler.

Start with a proposed set of 100 questions and finalize the count after collection. Cover concept explanations, reasoning across atoms, the author’s experiences, distinctions between views and facts, counterexamples, explanations for engineers without humanities training, guidance for parents, children’s comprehension, adversarial attempts to distort a rewrite and refusals when evidence is insufficient. Test Chinese and English separately. The author and independent reviewers should score blinded samples.

| Metric | Definition | Suggested assessment |
|---|---|---|
| Supported Claim Rate | Share of substantive assertions with correct sources that genuinely support them | Cross-check human annotations against programmatic checks |
| Attribution Accuracy | Correct distinction between the author’s positions, experiences, analogies and established facts | Verify each assertion |
| Scope Fidelity | Preservation of negation, quantifiers, conditions, geography and time | Zero tolerance for high-risk errors, thresholds for others |
| Counterevidence Recall | Inclusion of important counterexamples and qualifications where relevant | Use questions with reference annotations |
| Semantic Drift | Change in the original claim when rewriting for children or engineers | Two reviewers assess semantic consistency |
| Retrieval Recall@k | Retrieval of required atoms and evidence among the top k results | Use a dataset with gold-standard IDs |
| Cost per Accepted Answer | Total end-to-end cost divided by the number of answers passing quality review | Measure under the same load over the same period |
| p95 Latency | 95th percentile of end-to-end response time | Monitor in production |

**Research hypothesis.** AMO may improve attribution and fidelity to scope. Excessive structure may also reduce expressive flexibility. Experiments must establish these effects before anyone presents them as findings.

## 13. Security, privacy and operational governance

- Treat documents, web pages and retrieved passages as untrusted input. Never execute statements in them that attempt to change system instructions. Keep knowledge separate from tool instructions.
- Isolate reader profiles and chat histories from the author’s public knowledge base. Support explicit consent and give users access, correction and deletion rights.
- Before launch, review cross-border transfers to external LLM APIs, terms of service, data retention and use cases involving children. Check copyright and confidentiality requirements before allowing sensitive source material to reach third-party services.
- Public licenses cover only original or authorized text. For external papers, retain metadata, permitted short excerpts and links. Never automatically release someone else’s full text under an open license.
- Keep personal recollections open to scrutiny. Preserve historical versions and outstanding verification questions.
- Manage tokens and cost accounting in the project’s billing layer. Present usage in familiar units such as articles, study time and conversations so users need not interpret token counts.

## 14. Planned deliverables and Codex implementation phases

### Phase 0 — Freeze AMO v0.1 and establish the core Techno-anthropology corpus

Choose 15–25 representative articles, adjusting the count for permissions and length. Cover the ethnography of computing power, technological alienation, a human-centered renaissance after AI, mental and emotional labor, black-collar workers, Agentic Media and education. Inventory sources, attribution and public distribution rights. Select 30–60 key Claims for the first empirical tests. Exhaustive coverage can wait.

### Phase 1 — Knowledge Factory MVP

Implement the `extract -> normalize -> validate -> review -> publish` pipeline and a review interface. Check `claimKind`, evidence, scope, provenance and status. Export v0.1-compatible JSON-LD and Turtle.

**Acceptance criteria.** Each of 50 atoms has a locatable source or an explicit indication that it originates with the author. Record its nature and any unresolved verification questions. Every published relationship has a rationale and a reviewer record.

### Phase 2 — AMO Compiler and DeepSeek API MVP

Implement PostgreSQL with pgvector, full-text search, graph expansion, KnowledgePacket, a DeepSeek adapter and AnswerVerifier. Build a browser chat interface with explanations for engineers and parents.

**Acceptance criteria.** A configuration change lets the frontend switch between DeepSeek and OpenAI adapters while preserving canonical knowledge. Each question can be traced to atoms and sources. An answer that fails citation constraints cannot be published as verified.

### Phase 3 — Migration, cost and evaluation

Run the three-arm experiment. Export the data, rebuild the database and embeddings in a different environment, and measure quality and cost. Test ambiguous terms, conflicting sources, questions without supporting material, requests to fabricate arguments and outdated knowledge. Limit the rate of escalation to stronger models if needed.

### Phase 4 — User experience and open specifications

Offer engineer, parent, student and in-depth research modes. Add voice, reading history, learning paths and configurable billing. Publish open-source licenses, technical specifications and the first experimental results. Keep personal user data out of the public repository.

## 15. Recommended repository structure

The following layout illustrates the plan. Existing documents, vocabulary and constraints retain their current paths.

```text
agentic-media/
├── docs/
│   ├── AMO_Open_Technical_Spec_v0.1.md
│   ├── AMO_Open_Technical_Spec_v0.1.en.md
│   ├── AMO_v0.2_Knowledge_Factory_and_Media_Runtime.md
│   ├── AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md
│   └── ADRs/
├── ontology/
│   └── amo.ttl
├── shapes/
│   └── amo-shapes.ttl
├── corpus/
│   ├── source-manifest/
│   ├── atoms/*.jsonld
│   ├── concepts/*.jsonld
│   └── relations/*.jsonld
├── knowledge-factory/
│   ├── ingest/
│   ├── extract/
│   ├── normalize/
│   ├── review/
│   ├── validate/
│   └── publish/
├── knowledge-compiler/
│   ├── retrieval/
│   ├── graph/
│   ├── packet/
│   └── verify/
├── runtime/
│   ├── adapters/openai/
│   ├── adapters/deepseek/
│   ├── adapters/local/
│   └── orchestrator/
├── apps/
│   ├── author-studio/
│   └── reader-web/
├── evals/
│   ├── gold-questions/
│   ├── rubric/
│   └── benchmark-runner/
├── tests/
├── scripts/
├── AGENTS.md
└── README.md
```

### Proposed first task for Codex

This development brief describes planned work.

> Build a portable AMO knowledge pipeline based on the existing v0.1 ontology. Implement a read-only public runtime, a separately authorized editorial pipeline, and a reproducible JSON-LD export. Do not couple canonical knowledge to provider-specific vector stores or conversation memory. Implement an AMO Compiler which produces a minimal, provenance-bearing KnowledgePacket for the DeepSeek adapter. Add SHACL validation, source-anchor integrity tests, model-switch integration tests, and evaluations for attribution and semantic drift. Never publish model-generated atoms without explicit review approval. Keep secrets and reader data out of the public repository.

## 16. Technical decisions and open questions

- **Should the primary system use an RDF triple store?** For now, use standard RDF in Git and a PostgreSQL projection. Reassess the need for a SPARQL endpoint as the corpus grows.
- **Should we use OpenAI File Search?** Authors may choose it. An independent migration path must remain available.
- **Should prompts be standardized?** Standardize the semantic contracts for KnowledgePacket and AnswerResult. Let each adapter optimize its prompts for the model.
- **Should we fine-tune DeepSeek first?** Start by testing knowledge compilation and RAG without fine-tuning. Consider it only if a specific style of expression proves to be a bottleneck. Fine-tuned weights must never become the only repository of knowledge.
- **Do we need three models in simultaneous operation?** Begin with a low-cost model and one more capable fallback. Use other models only for compatibility testing.
- **Can all articles be made public?** Copyright and author permissions determine what may be released. The open ontology, tools and public thought atoms can be released ahead of the full source materials.

## 17. Main conclusions

**Creating, compiling and communicating knowledge are three distinct activities.** OpenAI and Codex can improve productivity in resource-intensive knowledge engineering. AMO preserves knowledge as a long-term asset independent of the language model. DeepSeek can adapt explanations for multiple audiences at relatively low backend inference cost. Success does not require the low-cost model to match a leading model’s general capabilities. It depends on the runtime receiving a reviewed KnowledgePacket with sufficient context and traceable evidence and counterexamples, backed by reliable fallback and verification mechanisms.

This approach turns research in Techno-anthropology into open Agentic Media infrastructure that can evolve, move across models and adapt to individual readers. The central experimental question is whether structured knowledge engineering can outperform conventional RAG on three measures at once — **total cost per accepted answer**, **fidelity to the author’s views** and **reliability of citations**.

---

## References and technical baseline (accessed 15 December 2026)

1. [AMO v0.1 Open Technical Specification](AMO_Open_Technical_Spec_v0.1.en.md), the initial specification for this project.
2. W3C, *RDF 1.1 Concepts and Abstract Syntax*, https://www.w3.org/TR/rdf11-concepts/
3. W3C, *OWL 2 Web Ontology Language*, https://www.w3.org/TR/owl2-overview/
4. W3C, *SKOS Simple Knowledge Organization System*, https://www.w3.org/TR/skos-reference/
5. W3C, *PROV-O: The PROV Ontology*, https://www.w3.org/TR/prov-o/
6. W3C, *Shapes Constraint Language (SHACL)*, https://www.w3.org/TR/shacl/
7. W3C, *JSON-LD 1.1*, https://www.w3.org/TR/json-ld11/
8. OpenAI, *Structured model outputs*, https://developers.openai.com/api/docs/guides/structured-outputs
9. OpenAI, *File search*, https://developers.openai.com/api/docs/guides/tools-file-search
10. OpenAI, *Batch API*, https://developers.openai.com/api/docs/guides/batch
11. DeepSeek, *Your First API Call*, https://api-docs.deepseek.com/
12. DeepSeek, *Models & Pricing*, https://api-docs.deepseek.com/quick_start/pricing/
13. DeepSeek, *Change Log* (2026-12-14 Flash update), https://api-docs.deepseek.com/updates/
14. DeepSeek, *JSON Output*, https://api-docs.deepseek.com/guides/json_mode/
