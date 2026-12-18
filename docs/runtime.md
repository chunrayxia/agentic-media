# AMO reader runtime

[Sample AnswerResult](../examples/answer-productivity.json) · [Compiler](compiler.md) · [DeepSeek adapter](../runtime/deepseek.py) · [Answer Verifier](../runtime/verifier.py) · [Tests](../tests/test_runtime.py)

The command runs the v0.1 graph through the compiler and turns its v0.2 KnowledgePacket into a traceable answer. Choose one mode explicitly.

| Mode | Input | Network | Result |
|---|---|---|---|
| `--demo` | Original reference kit | None | Handwritten illustration, marked `demo_unverified` |
| `--deepseek` | Reviewed graph and trusted approval manifest | Up to two billable DeepSeek calls | `packet_checked` answer or refusal |

## Try the offline example

Use Python 3.12 in a virtual environment at the repository root.

```sh
python -m pip install -r requirements.txt
python -m runtime --demo --audience engineer "Why am I still busy when I code faster?"
python -m runtime --demo --audience parent --language zh-Hans "生产率提高为什么不一定增加自由时间？"
python -m runtime --demo --audience student --json A027
```

The compiler selects the atoms. A fixed illustration for the selected audience then shows how they could be presented. In the engineer example, a team might spend the time saved by a faster build pipeline on shipping more features. In the parent example, a teacher might assign more exercises. Both answers retain A028's qualification about how gains are distributed.

The templates are tied to the original graph digest. They do not answer arbitrary questions. The verifier checks statement structure, atom IDs, claim kinds and source bindings. No model reviews the preview. The kit has draft records and simulated sources, so passing it to `--deepseek` deliberately fails before any HTTP request.

## Run with DeepSeek

1. Prepare a trusted local JSON-LD or Turtle graph of public material. Use the [compiler's editorial approval procedure](compiler.md#strict-mode-and-editorial-approval) to supply its matching release digest, source locators, licenses and explicit approvals. The repository includes no production approval manifest. Never mark a placeholder as verified.
2. Set `DEEPSEEK_API_KEY` in the process environment using a secret manager or a hidden prompt. Keep keys, approval files and private requests outside the repository.
3. Confirm that the question and selected material may be sent to DeepSeek. Run the example below with your own paths and a question your corpus covers.

```bash
# Bash, interactive terminal
read -rs -p "DeepSeek API key " DEEPSEEK_API_KEY
export DEEPSEEK_API_KEY
python -m runtime --deepseek --graph /path/to/reviewed.ttl \
  --manifest /path/to/approvals.json --audience engineer --language en \
  --json "What determines whether productivity gains become free time?"
unset DEEPSEEK_API_KEY
```

The adapter uses [DeepSeek chat completions](https://api-docs.deepseek.com/) with `deepseek-flash`, non-streaming [JSON output](https://api-docs.deepseek.com/guides/json_mode/), a 4,096-token output ceiling per call and a 45-second socket timeout. It sends the question and compiled packet, including source metadata, for generation. The review call sends that packet again with the proposed statements. It never sends the entire approval file. There are no automatic retries, redirects or fallback providers. A rejected answer can still incur charges.

## What the verifier checks

1. **Before transmission** the compiler enforces SHACL, publication status, release identity and source approvals. The adapter rechecks eligibility, publication and source flags. Only use packets from the trusted compiler. Never accept a reader-supplied packet as proof of approval.
2. **After generation** the verifier requires one passage per selected atom in plan order. Each must match the exact atom ID, claim kind and sorted set of claim and evidence source IDs. Missing qualifiers, extra prose fields, unexpected citation IDs and common inline citation markers cause refusal. The renderer adds atom labels and copies source locators from the compiler.
3. **Before rendering** a separate call to the same model checks each passage for support, scope, attribution, counterevidence and relevance. Every flag must be a JSON boolean true for every atom. An incomplete response or failed check withholds the whole answer.

The second pass can share the generator's mistakes. It only sees the packet and does not open original sources, establish factual truth or independently verify rights. Exact ID matching checks the permitted references, not whether each passage follows logically from those sources. `packet_checked` is a prototype consistency check. Sensitive or consequential answers still need human review.

## Inspect the result

Without `--json`, stdout contains reader-facing text with atom labels. With `--json`, it includes the request, release digest, model, verification status, per-atom statements, revisions, attribution, scope and citation locators. The trace includes the original question. Treat it accordingly.

Refusals exit with code 2, leave stdout empty and write a JSON reason to stderr. For example, `unpublished_record` means a selected record is still ineligible, `citation_mismatch` means source IDs differ, and `semantic_review_failed` means at least one review check failed. For `deepseek_http_429`, check provider limits before retrying.

## 中文使用说明

在项目根目录安装依赖后，执行上方的 `--demo` 示例即可离线试用。用 `--audience` 选择工程师、家长、学生或普通读者，分别对应 `engineer`、`parent`、`student`、`general`。用 `--language zh-Hans` 输出简体中文，添加 `--json` 查看原子编号、版本、适用范围和来源定位。

离线模式使用预先编写的样例，来源尚未核实。正式调用须另备经审核的公开知识图谱、与版本匹配的授权清单和环境变量 `DEEPSEEK_API_KEY`。运行 `--deepseek` 会向服务商发送问题及知识包，最多产生两次计费请求。第一次生成回答，程序核对引用后，第二次由同一模型复核语义。核验失败时不输出答案。复核通过仅表示回答通过了知识包一致性检查，不能替代独立事实核查。

## Reproduce the tests

```sh
python -m unittest discover -s tests -v
```

Tests use a synthetic release in memory and replace the HTTPS connection with simulated responses. They exercise the CLI, request construction, response parsing, review and refusal paths without credentials or network charges. They do not measure live provider quality.
