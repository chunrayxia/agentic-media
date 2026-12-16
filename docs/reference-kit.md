# Moving to the AMO v0.1 Open Reference Kit

[English overview](../README.md) · [中文使用说明](../README.zh-CN.md)

The kit replaces the [initial demonstration](https://github.com/chunrayxia/agentic-media/tree/b57df42ed401e29d3509ea6021705e3d9f65a839). The specification remains a v0.1.0 discussion draft. The supplied OWL vocabulary and both example serializations are preserved. The validator combines the kit's constraints with additional checks from the earlier demo.

## Updating queries

The vocabulary prefix changed from `https://example.org/amo/` to `https://example.org/amo/ontology#`. Instance identifiers still use `https://example.org/amo/id/`. Change vocabulary terms separately from instance IDs. See the [working query](../queries/qualifications.rq).

| Earlier demo | Reference kit |
| --- | --- |
| `amo:centralClaim` | `amo:hasClaim` |
| `amo:concept` | `amo:hasConcept` |
| `amo:status` | `amo:reviewStatus` |
| `amo:subjectAtom`, `amo:relationKind`, `amo:objectAtom` | `amo:relationSubject`, `amo:relationPredicate`, `amo:relationObject` |
| `amo:rationale` | `amo:relationJustification` |
| Evidence text in `dct:description` | `amo:evidenceText` |
| Evidence source in `prov:wasDerivedFrom` | `amo:sourceRecord` |
| `id:relation/R1` | `id:relation/R001` |

Claim and relationship provenance still uses `prov:wasDerivedFrom`. Each atom also needs a string identifier in `dcterms:identifier`. The kit uses SKOS concepts and language-tagged text for claims, scope notes, evidence and relationship justifications.

## Interpreting the data

A028 qualifies A027. Its wording and the scope note for C027 differ from the earlier demo. Section 6 illustrates the claim structure in abbreviated form. Use the [JSON-LD file](../examples/atom-productivity.jsonld) for exact values and its context for parsing.

The source record `id:source/author-note-001` and author identity are simulated. For reproducible comparisons, pin the Git commit as well as the draft version. The example identifiers and revision numbers alone do not distinguish these two demonstrations.
