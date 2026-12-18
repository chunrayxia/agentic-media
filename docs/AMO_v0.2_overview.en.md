# AMO v0.2 · Knowledge Factory and Media Runtime

**English overview of Dr. Chun Xia’s [Chinese architecture draft](AMO_v0.2_Knowledge_Factory_and_Media_Runtime.md)** · [Full English translation](AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md) · 15 December 2026 · [CC BY 4.0](../LICENSE.md)

This overview summarizes a proposed architecture for Agentic Media. The [v0.1 specification](AMO_Open_Technical_Spec_v0.1.en.md) still defines the semantics. The [reference kit](reference-kit.md) demonstrates graph validation and portability. The [local compiler prototype](compiler.md) implements a first pass at packet assembly. The [command-line runtime](runtime.md) adds a DeepSeek adapter and answer checks. The hosted services below remain proposals.

## One question, two audiences

An engineer asks, “If AI helps me write code faster, why am I still so busy?” A team may raise its delivery targets. A parent might ask whether a child who finishes homework faster should receive more exercises. Both examples illustrate the same qualification. Greater productivity *does not necessarily* give people more control over their time. Whether people gain free time depends in part on how an organization distributes the gains.

## How the proposed system would answer

1. **Knowledge Factory.** Record provenance and reuse rights, extract candidate claims, validate them and send them for human review. Publish approved versions as portable JSON-LD and Turtle. OpenAI and Codex are proposed tools for this editorial work.
2. **AMO Compiler.** Find relevant concepts and claims through text, vector and graph retrieval. Check access rights and review status. Compile a small `KnowledgePacket` with the claim, its limits, counterevidence and permitted citations for the current request.
3. **Media Runtime.** Choose a prewritten response or an appropriate model adapter. The draft proposes DeepSeek Flash for routine explanations. Check the resulting assertions and citations against the packet. If the evidence falls short, qualify the answer, decline or escalate for review.

Only the editorial process can revise the canonical graph. Reader corrections enter a separate review queue. Search indexes and caches can be rebuilt. Reader profiles and conversations stay separate from the public graph.

## Decisions for reviewers

| Question | Why it matters | Suggested first check |
|---|---|---|
| Which IDs and relations can enter the graph? | The draft's AT-028 and the kit's A028 express different claims. The proposed Motivates link targets a MediaUnit outside the v0.1 atom relation rules. | Review mappings by meaning. Select one claim kind per claim and keep new relationship types outside v0.1 until agreed. |
| What counts as verified? | Section 7 deliberately pairs Published status with an unverified citation. AT-029 is referenced without its full record. | Test that the verifier withholds a verified result when a source is unverified or a required qualifier cannot be resolved. Preserve attribution for interpretations. |
| How can the experiment isolate the compiler's effect? | Switching models and retrieval methods together would confound the result. | Compare ordinary retrieval and compiled packets on the same model first. Hold inputs fixed for the subsequent model comparison. |

## What would count as progress?

A useful first milestone is an offline packet test with one reviewed source, one claim, one qualification and one deliberately invalid citation. The existing demo atoms are drafts. They should remain excluded from a production path that requires published records.

The proposed evaluation compares fidelity, attribution, citation support, latency and total cost per accepted answer. Section 11 estimates **$10.80 to $21.60 per 10,000 requests** at the stated token volumes and cache-miss rates. That estimate covers model tokens alone. Actual costs and performance remain unmeasured.
