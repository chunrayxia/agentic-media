# AMO Compiler prototype

[View a compiled packet](../examples/packet-productivity.json) · [Source](../scripts/compile_packet.py) · [Tests](../tests/test_compiler.py) · [Architecture RFC](AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md)

The compiler implements a local version of section 7 of the RFC. It turns a question and an AMO graph into a JSON `KnowledgePacket` for a downstream adapter. It stops before text generation. It makes no model calls and does not write to the corpus.

## Try it

Run from the repository root with Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m scripts.compile_packet --demo --audience engineer "Why am I still busy when I code faster?"
python -m scripts.compile_packet --demo --language zh-Hans --audience parent "生产率提高为什么不一定增加自由时间？"
python -m scripts.compile_packet --demo --graph examples/atom-productivity.ttl A028
```

In the first example, look at `knowledge[0]`. A027 says that higher productivity does **not necessarily** increase discretionary time. The supporting argument describes rising targets. The challenge describes shorter hours. A028 qualifies A027 by identifying the role of institutional arrangements. The compiler retains both sides and the direction of the link. The identifiers come from the v0.1 kit, so A028 is distinct from the RFC's illustrative AT-028.

The demo is for inspection only. The simulated source appears with `verified: false` and the packet sets `eligible_for_generation: false`. The presentation plan varies by audience. The language option specifies the desired output language for the reader runtime. Original claims and evidence stay in their source language.

### 中文快速说明

在仓库根目录安装依赖后，运行上面的第二条编译命令即可查看家长版知识包。也可以直接用 `A027` 或 `A028` 查询。编译器读取 v0.1 样例，用 SHACL 检查结构，检索中心命题并展开一跳关系，保留限定条件、正反论据与出处。输出是 JSON 知识包，供后续模型适配器使用。当前原型不调用模型，也不改写原文。

默认严格模式要求记录已发布、来源已核实且允许公开使用。原始示例为草稿，省略 `--demo` 时应返回 `unpublished_record`，退出码为 2。演示模式仅供检查样例，不能把模拟出处当作已核实的证据。

## What the compiler does

1. **Locate.** Validate the graph against the kit’s SHACL shapes. Require distinct atom IDs. Match an exact ID or rank by claim terms and concept labels. English words, Chinese character pairs and a small bilingual glossary support the kit. Ties use atom ID. An unrelated question can yield `no_match`. Lexical overlap alone cannot establish relevance.
2. **Constrain.** Check the focus and all incoming and outgoing one-hop assertions, their endpoints and sources. Reject the request if the selected neighborhood fails policy. The compiler does not silently omit a contested link or retry a weaker candidate.
3. **Plan.** Put the focus first, then adjacent atoms ordered by ID. Preserve the direction of each relationship. Select presentation guidance for `general`, `engineer` `student` or `parent`. Only the focus gets a full one-hop expansion. Multi-hop reasoning remains out of scope.
4. **Package.** Emit the request, retrieval and answer plans, original claims and scopes, attribution, evidence, relationships, citation manifest and generation rules. The default maximum is six atoms. Set `--max-atoms` from 1 to 8. A one-atom budget refuses the two-atom example. A second limit of 32 KiB applies to the unindented UTF-8 JSON before pretty printing.

## Strict mode and editorial approval

```sh
python -m scripts.compile_packet A027
```

This command intentionally refuses the bundled draft. A successful invocation prints one JSON packet to stdout and exits 0. A policy refusal leaves stdout empty and writes a JSON reason to stderr with exit code 2. For example, `{"refused":"unpublished_record"}`.

For a separate, reviewed public corpus, provide a trusted local graph and an independently maintained approval manifest.

```sh
python -m scripts.compile_packet --graph reviewed.ttl --manifest approvals.json A027
```

The paths above are illustrative. The repository contains no approved production corpus. The following manifest illustrates the required shape with a deliberately unapproved source.

```json
{
  "corpus_release": "amo-graph-<digest>",
  "sources": {
    "https://example.org/source/1": {
      "locator": "article.md#section-2",
      "public": false,
      "verified": false,
      "license": "CC-BY-4.0"
    }
  }
}
```

To identify a reviewed graph, run the following from the project root.

```sh
python -c "from pathlib import Path; from scripts.compile_packet import load_graph, release_id; print(release_id(load_graph(Path('reviewed.ttl'))))"
```

The release ID hashes RDFLib's isomorphic graph digest. Equivalent graphs in the two supported serializations share an ID under the pinned dependency versions. Any graph change requires review of the new digest. The ID is a content check, not a signature.

Strict mode requires `Published` atoms and relationships. Each selected source IRI must have a matching locator, a nonempty license and explicit boolean approvals for both public use and verification. The kit's DEMO locator is denied. These fields record an editor's decision. The compiler cannot check rights, read the cited passage or prove entailment. A passing packet is eligible for downstream processing only. The [Answer Verifier](runtime.md) checks generated assertions against this packet.

**Trust boundary.** Use only trusted, prefiltered public input files. Never let a reader supply the approval manifest or set demo mode in a public service. This CLI has no authentication, signature verification or per-user permissions. It accepts local Turtle and the kit's JSON-LD subset with absolute IRIs and inline prefix definitions. Do not use it as a sandbox for arbitrary RDF. Packets echo the question, so keep personal queries out of public artifacts.

## Reproduce the checks

```sh
python -m unittest discover -s tests -v
```

The [compiler tests](../tests/test_compiler.py) compare both formats against the checked-in packet, exercise the CLI refusal path and simulate an approved release in memory. The simulation grants no real-world approvals. The [reader runtime](runtime.md) supplies a DeepSeek adapter and answer checks. PostgreSQL and embedding retrieval remain future work.
