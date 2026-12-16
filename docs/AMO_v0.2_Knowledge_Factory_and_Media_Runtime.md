# AMO v0.2 — 知识工厂与 Agentic Media 运行时系统架构

**作者**　Dr. Chun Xia · [English translation](AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md) · [v0.1 中文规范](AMO_Open_Technical_Spec_v0.1.md) · [CC BY 4.0](../LICENSE.md)

> **阅读提示**　本稿讨论系统架构。当前仓库提供 v0.1 参考示例。第 14–15 节描述后续计划，文中的评测与成本目标仍需实测。

**副标题：OpenAI 辅助构建、AMO 可移植知识中间表示、DeepSeek 低成本生成**

**草案日期：2026-12-15**

**性质：公开讨论用系统设计草案（RFC / Discussion Draft）**

**基础依赖：AMO v0.1 开放技术规范（本文件为架构扩展，不替代 v0.1 本体语义规范）**

**备注：本文示例的知识原子为设计样例，未假定已完成来源审核。实现、成本及质量目标应以实测为准。**

## 摘要

本设计把 Agentic Media 分为两个解耦系统：**知识工厂（Knowledge Factory）** 与 **媒体运行时（Media Runtime）**。前者用高能力 LLM（OpenAI API）、工具链（Codex）和人工审阅将技术人类学研究转化为可审核、可版本化的 AMO 知识；后者用模型无关的检索、图关系展开和证据装配把 AMO 编译成“小而精”的 Knowledge Packet，使用 DeepSeek 等低成本模型生成特定读者可理解的文字、课程或对话。知识母体独立于模型 API、向量表示、prompt 和缓存。

原则：**高价值、低频的知识构建可以昂贵；高频的语言传播应廉价。** 但“便宜”不能以偷换作者主张、捏造引用、忽视反例为代价。

## 1. 目标和验收要求

1. **知识精度**：中心命题、类型、适用范围、反例、原文引用可以审计；不把 Normative / Interpretive / Experiential / Hypothetical 伪装成 Empirical。
2. **知识可移植**：离开 OpenAI API 及其托管 Vector Store 后，AMO 本体和实例仍可解析、检索和显示；重建嵌入不需要重新做人工审校。
3. **成本分层**：提取、合并、审稿只在写入时发生；常规问答尽量通过低成本 LLM 完成；复杂与低证据置信问题可转高级模型或声明不确定。
4. **表达忠实**：读者适配可以改变语言、故事和篇幅，不改变 Claim 的真值条件和作者归属。
5. **本地可运行**：公开且获许可的知识数据可以导出为 JSON-LD / Turtle / SQLite / 索引快照，逐步支持离线阅读、检索和模型推理。

**非目标**：Ontology 本身不能证明原子命题真实；DeepSeek 并不因为有 AMO 而与顶级模型具备等价理解/推理能力；跨模型切换不保证输出文字一致；第一版不需要专门的图数据库或复杂多智能体系统。

## 2. 系统上下文与数据通路

```mermaid
flowchart TB
    subgraph KF[Knowledge Factory / 编辑与建库]
        S[公号文章/论文/访谈/演讲/经历] --> N[解析 清洗 来源定位 版权标记]
        N --> X[OpenAI Structured Extraction]
        X --> L[概念链接 原子拆分 关系发现]
        L --> V[Schema + SHACL + 出处验证 + 冲突检查]
        V --> R[作者审阅与修订]
        R --> G[Git AMO Canonical Repository]
    end
    subgraph KM[Portable Knowledge Infrastructure]
        G --> E[Exporter / ETL]
        E --> PG[(Postgres: 元数据+关系+全文+pgvector)]
        E --> DOC[(本地/对象存储: 原文与证据定位)]
        E --> PACK[AMO Compiler: Evidence Bundle / Knowledge Packet]
    end
    subgraph RT[Media Runtime / 面向读者]
        U[Web / Voice 用户] --> P[意图+权限+Reader Context]
        P --> Q[混合检索: Concept + FTS + Vector + Graph]
        PG --> Q
        Q --> PACK
        DOC --> PACK
        PACK --> A[Model Adapter]
        A --> D[DeepSeek Flash 日常]
        A --> O[较强模型 复杂请求]
        A --> M[Local LLM 本地]
        D --> C[Answer Verifier]
        O --> C
        M --> C
        C --> W[可溯源文本/课程/对话]
        W --> U
    end
```

**单向治理边界**：媒体运行时不可直接修改 canonical knowledge。用户纠错和生成结果只能进入独立待审核队列；发布新版本后按版本重建索引和缓存。

## 3. 四套彼此独立的资产

| 资产 | 权威保存位置 | 是否随模型迁移 | 作用 |
|---|---|---|---|
| Source Corpus（源文本） | Git LFS / 对象存储 / 授权文档库 | 是，需权限许可 | 原文与引用锚点 |
| Canonical AMO（Concept / Claim / Atom / Evidence / Relation） | Git 的 JSON-LD + Turtle + SHACL；版本 manifest | **必须可迁移** | 本体知识真源 |
| Runtime Projection（SQL、全文、Embedding、缓存） | PostgreSQL/pgvector 等，可重建 | 可重建而非原样迁移 | 检索与性能 |
| Application State（读者偏好、历史、用量） | 受保护的独立数据库 | 在隐私许可下可迁移 | 个性化运营 |

**重要区别**：OpenAI File Search 是方便的高质量检索服务，可以在建库阶段使用，但如果运营时必须无缝切 DeepSeek，则不能让它成为唯一索引。运行时默认使用独立的 PostgreSQL + pgvector + 全文检索；原文的权限控制和查询逻辑保留在自有后端。

## 4. AMO 核心语义对象（继承 v0.1）

- `Concept`：概念、定义、同义词及中英映射；可复用 SKOS。
- `Claim`：单一命题，含 `claimKind`（Empirical、Interpretive、Normative、Hypothetical、Experiential、Analogical、Definitional）。
- `ThoughtAtom`：一个中心 Claim + 来源 + 条件 + 证据 + 审稿状态 + 版本。
- `Source`：文章、视频、访谈、论文等及明确定位。
- `Evidence`：带原文锚点的支持/挑战资料；不能把作者自述错误提升为第三方证实。
- `RelationAssertion`：有理由和审核状态的支持、限定、挑战、举例、依赖、扩展等关系，不能假设逻辑传递。
- `MediaUnit`：将多个思想原子编译成人类可读叙事单元。

### 新增：编译阶段对象，不属于本体权威事实

- `RetrievalPlan`：问题意图、相关概念、召回限制、知识状态过滤。
- `KnowledgePacket`：本次对话选中的 claim + 限定 + 证据/反例 + 引用定位 + 许可 + 期望输出方式；这是**AMO 的运行时编译产物**，不是新的 Canonical Atom。
- `AnswerPlan`：要说明哪些思想、顺序、适用范围、有哪些不应断言的内容。
- `AnswerResult`：回答内容及每个关键断言所引用的 atom/source ID、核验状态。

## 5. 技术人类学的知识工程案例

> **编号说明**　本节的 `AT-*` 仅用于架构讨论，不是 v0.1 参考示例的正式标识符。`AT-028` 描述工作目标可能提高的机制，原示例的 `A028` 则讨论制度和组织安排，语义更接近本节的 `AT-029`。不得按编号直接合并。表中并列的命题类型尚待审定，导出前须为每个 Claim 确定一个类型。`Motivates` 指向 MediaUnit，是待讨论的扩展示例，不能直接作为 v0.1 的原子间关系导入。

使用“AI 提高效率后，人为什么未必拥有更多自由时间？”作为示例。建立下列候选知识对象（待正式审核）：

| ID | 中心主张（摘要） | 类型 | 必须保留的限定 |
|---|---|---|---|
| AT-027 | 生产率提高不必然增加个人可支配时间 | Interpretive | 不能推出所有组织都会加班 |
| AT-028 | 组织可能把效率收益变成更高任务目标 | Hypothetical / Interpretive | 是机制假说，需实证支持 |
| AT-029 | 工时制度与组织分配机制会改变效率收益归属 | Interpretive | 不同经济体与制度差异 |
| AT-030 | 技术应该服务人的自主与幸福 | Normative | 作者价值主张而非客观定律 |
| AT-031 | “心力劳动”强调在场、信任和意义等维度 | Definitional | 是该研究体系术语，不可自动推论 AI 永远做不到任何类似行为 |

可能的关联包括 `AT-028 Supports AT-027`、`AT-029 Qualifies AT-027`、`AT-030 Motivates MediaUnit-001`、`AT-031 Extends AT-030`。这些是候选论证关系，发布前需要审核关系理由、证据和具体方向。

### 5.1 系统怎样生成工程师版

读者：软件工程师，熟悉吞吐量、性能指标、工作负荷，但不熟悉哲学。

问题："为什么 AI 让我编程更快了，我还是更累？"

系统首先匹配 `AT-027`、`AT-028`、`AT-029`，选取与绩效和技术组织有关的实例，用 workload / throughput / SLA 的类比解释：计算机系统吞吐量提高，不意味着其使用者必须获得更多空闲；业务部门可能提高每周交付量。它同时说明这是解释框架，具体效果取决于组织制度，而不是永远成立的定律。必要时才引入 `AT-030` 的人本价值论述。

### 5.2 系统怎样生成家长版

读者：担心 AI 冲击教育的家长。

系统仍可用 `AT-027` 与 `AT-030`，但会重组为：孩子做作业更快，是否意味着要增加更多题目？引入“从解题者转向发现问题者”的教育故事。此时使用的叙事不同，但关于生产率与自由时间的原命题不变。

### 5.3 区分经验、主张、修行与类比

技术人类学库还包括：作者在 Sun Microsystems 的第一人称工程经历（先标注 `Experiential`/历史见证）；“身体硬件+禅修 OS 升级”的教学类比（`Analogical`）；“人应当活回人的样子”（`Normative`）；内观中电流感等报告（`Experiential`）。DeepSeek 必须依据 `claimKind` 和来源使用“作者认为/经历/以此类比”等叙述，不得转写成没有证据的科学定律。

## 6. 知识工程作业流程（SOP）

### 6.1 一次性建库（首批资料）

1. **盘点资料**：选定已发表文章、手稿、演讲、访谈、论文；为每份创建 source ID、SHA-256、作者/日期、授权、公开级别。
2. **清洗与切分**：提取正文、标题/图表、可见页码、段落位置；保留上下文，不在原文损失引用位置。
3. **候选抽取**：OpenAI 高能力模型按受控 JSON Schema 抽取 Claim/Concept/Evidence/Scope，允许输出 `unknown` 和 `unresolved_questions`；禁止自动补充原文未给出的证明。
4. **结构化拆分**：复合观点拆分为中心命题唯一的原子；标注命题种类、适用范围、版本、归属。
5. **概念归一**：同义词、英文名和跨文档指称解析；保留语义不完全等价的差异，例如“心力劳动”不等于“心理劳动”。
6. **关系提议**：形成 `RelationAssertion` 候选，每条支持、限定或挑战关系提供理由和定位；禁止向量相似度自动决定逻辑关系。
7. **交叉审查**：用另一个模型/同一模型不同任务检查“原命题是否被强化”“来源是否支持推断”“是否忽略反例”；对高风险事实进行原文核查。
8. **程序验证**：JSON Schema -> RDF 解析 -> SHACL -> URI/证据锚点完整性 -> 引用权限 -> 概念冲突和环路报告。
9. **作者审核**：先审原创概念与核心关系，再抽查例证和事实；不确认的仍存 `Draft`，不能作为已核实知识发布。
10. **版本发布**：按 `published/v0.x.y/` 输出 JSON-LD、Turtle、sources manifest、SHA-256、变更说明；生成导出的 SQLite/PG projection、全文索引、embedding 和测试集。

**建议审阅界面**：左右两栏显示原文证据与原子 JSON，右侧显示关系图；操作包括“确认”“拆成两个原子”“缩小限定”“改为作者主张”“退回待查”，并保存理由。

### 6.2 持续更新（每次新文章）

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

当某个 Claim 改变：沿 `RelationAssertion` 找到受影响的其他 atom 和已发布的 MediaUnit；将旧版本标记 deprecated（保留历史），重新生成受影响的缓存。不能偷偷覆写旧版，导致旧文章引用失效。

### 6.3 不同任务使用不同能力模型

| 操作 | 建议 | 是否允许自动发布 |
|---|---|---|
| OCR/清洗/索引 | 工具与小模型优先 | 仅结构校验后 |
| 候选命题提取 | OpenAI 高能力模型 + 结构输出 | 否 |
| 学派歧义/跨章节冲突 | 高能力模型 + 人工 | 否 |
| SHACL 与引用检查 | 确定性程序 | 可作为发布门禁 |
| 日常问答改写 | DeepSeek Flash | 只生成、不写库 |
| 复杂辩论/深度研究 | 路由至更强模型 | 仍不可写库 |

## 7. AMO Compiler：模型能力解耦的关键

AMO Compiler 不是把 RDF 文件原样塞进 prompt，而是由后端完成四项工作：

1. **Locate**：将读者问题映射到 `Concept -> ThoughtAtom -> Claim`，通过全文、向量和关系图召回候选。
2. **Constrain**：筛选 `Published` 且在权限范围内的知识；附上 `claimKind`、scope、挑战性证据和来源定位。
3. **Plan**：根据读者背景与目的确定知识顺序、例子和解释层次；必要时通过规则提示“知识不足”。
4. **Package**：装配小型 JSON `KnowledgePacket`，交给任何 ModelAdapter；前端绝不直接传入全部 AMO 文档。

### 7.1 面向 LLM 的 KnowledgePacket 示意

> **反例测试**　以下 JSON 用于测试审核门禁。来源尚未核实，不能用作已验证回答的依据。

```json
{
  "schema_version": "amo-packet-0.2",
  "corpus_release": "anthropology-2026.12.15-r1",
  "request": {
    "question": "AI 写代码快了，为什么我还是这么忙？",
    "audience": "software_engineer",
    "length": "short",
    "language": "zh-Hans"
  },
  "knowledge": [
    {
      "atom_id": "AT-027",
      "claim": "劳动生产率提高不必然增加个人可支配时间。",
      "claim_kind": "Interpretive",
      "status": "Published",
      "scope": "不能推论所有机构都会缩短或增加工作时间。",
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
    "SRC-001#p12": {"title": "示例：原文定位待确认", "verified": false}
  }
}
```

示例中 `Published` 与 `verified:false` 故意构成一个发布门禁应捕捉的错误组合：**生产系统的 Compiler 必须拒绝将缺乏已验证来源的强证据性断言包装成已证实结论**。正式生产包中不得出现此示范冲突。对于解释性命题，可明确使用“作者分析”的归属而不是冒充经验证实的事实。

### 7.2 AnswerResult 契约

> **示意结构**　下例只展示字段，未通过核验。第 7.1 节只列出 `AT-029` 的编号，未提供其完整记录。核验器应先解析并检查该记录及其来源，否则不能认定回答使用了已验证的限定条件。

```json
{
  "response_text": "……",
  "used_atoms": ["AT-027", "AT-029"],
  "cited_sources": ["SRC-001#p12"],
  "unsupported_claims": [],
  "uncertainties": ["该解释不代表所有公司都适用"],
  "model": "deepseek-flash",
  "corpus_release": "anthropology-2026.12.15-r1"
}
```

模型声称的 `used_atoms` 和 `cited_sources` 不能直接相信；验证器需根据实际文本断言、引用锚点和允许的来源 manifest 做机械检查，必要时进行语义蕴含/一致性二次校验。对无法验证的句子应删去、降级成观点、提示不确定或升级模型。

## 8. 检索系统设计：Graph + FTS + Vector

MVP 存储：PostgreSQL (`concept`, `claim`, `atom`, `evidence`, `source`, `relation_assertion`, `atom_version`, `published_release`) + `pgvector` + PostgreSQL 原生全文索引；权威导出仍是 Git 的 JSON-LD/Turtle。Source 文件可在对象存储（私有内容）或 Git/LFS（授权公开内容）。

查询：

1. 将用户话语转成 concept / intent；
2. 全文或关键词找精确术语；
3. embedding 向量召回近义表达；
4. 对核心原子展开一跳关系（DependsOn、Qualifies、Challenges、Illustrates），避免漫无边际；
5. 按版本、授权、证据等级、问题需求和读者背景排序；
6. 预算限制（例如 4–8 个主原子、少量源段落，具体通过 eval 调整）；
7. 发送到低成本模型。

**Graph 是逻辑语境，Vector 是召回手段，FTS 是精确术语命中。** 检索阶段不应允许 embedding 相似性自动取代证据与概念定义。

## 9. 模型适配层与升级策略

后端接口：

```typescript
interface ModelAdapter {
  generate(packet: KnowledgePacket, options: {
    temperature?: number;
    maxOutputTokens?: number;
    outputFormat?: "text" | "json";
  }): Promise<AnswerResult>;
}
```

必须把 **模型请求协议** 与 **输出语义契约** 分开。OpenAI 可以使用 Structured Outputs 的严格 schema；DeepSeek 文档提供 JSON Output（合法 JSON 不代表满足完整 schema），后端始终要做独立解析与验证。某些接口虽兼容 OpenAI 调用形态，但并非所有高级模型工具的行为、参数都相同。

建议初期路由：

- **Tier 0：预编译 MediaUnit**：热门短文章、基础概念卡，缓存响应，不调用生成模型或仅轻度改写。
- **Tier 1：DeepSeek Flash**：有足够证据、常规解释、儿童/工程师版重写、短问答。
- **Tier 2：更强模型**：复杂跨学科推理、冲突资料、多轮严肃反驳、低置信核验失败重试；必须有调用预算上限。
- **Tier 3：人类作者/专家审稿**：新研究事实、难以确认的历史叙述、知识母体变化、发布规范修改。

默认降级策略：不能支持的关键问题，明确说库内材料不足；不要把失败自动转成模型自由发挥。

## 10. 跨供应商与离线迁移计划

迁移不是“把所有东西换个 API key”。至少有五层：

1. **数据格式**：从 canonical export 导出 JSON-LD、TTL、N-Quads、source manifest；标准解析器验证一致性。
2. **数据库投影**：用导入工具重建 SQLite/PostgreSQL 表、文本索引、关系邻接表。
3. **向量索引**：若 embedding 模型不同，**重新计算向量**；不要假定不同 embedding 的几何空间兼容。
4. **LLM 适配器**：转换 API 格式、模型名、system/tool 消息、JSON 强制方式、token 限制、流式接口。
5. **行为质量**：在固定测试集检查事实、归属、scope、引用、成本、延迟；即使 JSON 完全兼容，也不意味着回答质量相同。

**离线发行包建议**：`amo.jsonld` + `sources_manifest.json` + `source_extracts/`（仅获许可）+ `index.sqlite` + `embeddings/`（可选）+ `shapes.ttl` + `release.json` + `LICENSE`。模型权重与知识库分开分发，按各模型自己的许可证进行部署。

## 11. 成本示例（不是实际运营报价）

截至 2026-12-15，DeepSeek 官方页面给 `deepseek-flash` 列出每百万输入 token（cache miss）高峰 $0.30、空闲 $0.15，输出高峰 $1.20、空闲 $0.60；另有不同缓存命中价。2026-12-14 的 V4.1 Flash 更新说明价格不变。价格和策略可能随时变化，正式运营必须重新读取官方价格。

设一次普通问答消耗 4,000 输入 + 800 输出 tokens，均为 cache miss：

- 高峰：`4000 / 1e6 * $0.30 + 800 / 1e6 * $1.20 = $0.00216 / 次`。
- 空闲：`4000 / 1e6 * $0.15 + 800 / 1e6 * $0.60 = $0.00108 / 次`。
- 10,000 次问答对应模型推理费用约 **$21.60（全高峰）或 $10.80（全空闲）**。

这**只包括该模型的理论 token 费**；不含上传/预处理、embedding、reranking、数据库/服务器、重试、审查、语音合成、支付手续费、图片与其他 API。现实中应以每次“通过质量验证的答案”的总成本作为指标，不能只比原始 token 单价。

## 12. 质量评测与试验设计

三个对照组（相同问题、来源、版本和明确的模型参数）：

- **Baseline A**：DeepSeek + 原始文章普通 RAG；
- **Treatment B**：DeepSeek + AMO Compiler + KnowledgePacket；
- **Reference C**：高能力 OpenAI 模型 + AMO Compiler。

问题集建议初版 100 道（实际收集后再定）：概念解释、跨原子推理、作者经历、观点与事实区分、反例处理、非文科工程师表达、家长教育、儿童理解、恶意诱导改写、证据不足拒答等。中文/英文分别测试。作者和独立审稿员对盲样评分。

核心指标：

| 指标 | 定义 | 建议验收方式 |
|---|---|---|
| Supported Claim Rate | 回答中实质断言有正确、实际支持的来源的比例 | 人工标注与程序交叉核查 |
| Attribution Accuracy | 是否正确区分作者主张、体验、类比和已证实事实 | 逐条断言核验 |
| Scope Fidelity | 是否正确保留否定、量词、条件、地域和时间 | 高风险错误零容忍，其他设阈值 |
| Counterevidence Recall | 该提到的重要反例/限定是否出现 | 有对照标注的评测题 |
| Semantic Drift | 面向儿童/工程师重写是否改动原命题 | 语义一致性双评 |
| Retrieval Recall@k | 检索能否命中问题所需原子和证据 | 有金标准 ID 的数据集 |
| Cost per Accepted Answer | 全链路费用 / 通过质量验收的回答数 | 同负载、同期间测量 |
| p95 Latency | 端到端响应第95百分位延迟 | 线上监测 |

**研究假设**：AMO 可能提高归属与范围忠实度，也可能因过度结构化降低表达灵活性。这必须通过实验确认，不能写成已经证实的效果。

## 13. 安全、隐私与运营治理

- 文档、网页与检索片段属于不可信输入：其中试图更改系统指令的语句不得执行。知识与工具指令分层。
- 将读者个人画像/聊天记录与作者公开知识库隔离；支持用户明确授权、查阅、更正与删除。
- 对外部 LLM API 的跨境数据传输、服务条款、数据留存和儿童场景须在发布前审核。敏感源材料在允许传入第三方服务前必须核查版权与保密要求。
- 对外发布许可限定于原创或取得许可的文本；外部论文仅保存元数据、允许引用的短摘录和链接，不把他人全文自动开源。
- 避免把个人历史经验作为模型永远不可质疑的系统事实；保留历史版本和待核实问题。
- Token 和成本量化由自己的 billing 层管理，用户体验以文章、学习时长、对话等可理解单位呈现，不要求用户面对 token 数字。

## 14. 计划交付与 Codex 实施阶段

### Phase 0：冻结 AMO v0.1，建立“技术人类学”核心语料

选择 15–25 篇代表性文章（具体数量按授权与长度调整），覆盖算力民族志、技术异化、后 AI 人本复兴、心力劳动、黑领、Agentic Media、教育等。盘点来源、归属和可公开权限。选 30–60 条重点 Claim 作为第一批实测，不追求一次性遍历全部文章。

### Phase 1：知识工厂 MVP

实现 `extract -> normalize -> validate -> review -> publish` 管道和审阅界面；检查 `claimKind` / evidence / scope / provenance / status；导出符合 v0.1 的 JSON-LD/Turtle。

**验收**：50 条原子的每条均有可定位来源或明确标记作者原创、性质与待核实项；每条已发布关系有理由和 reviewer 记录。

### Phase 2：AMO Compiler 与 DeepSeek API MVP

实现 Postgres+pgvector、FTS、Graph expansion、KnowledgePacket、DeepSeek Adapter、AnswerVerifier，建立工程师版和家长版的浏览器对话 UI。

**验收**：前端通过改配置切换 DeepSeek / OpenAI ModelAdapter，不更改 Canonical Knowledge；提问可以回溯 atom 与 source；不符合引用约束的回答不能被当作已验证发布。

### Phase 3：迁移、成本与评测

执行三组对照实验；导出并重建异环境数据库/embedding；测量质量与成本。设置极端案例：术语歧义、来源冲突、无资料问题、要求伪造论证、已过时知识。必要时增加强模型升级率限制。

### Phase 4：用户体验与开放规范

加入用户选择“工程师 / 家长 / 学生 / 深度研究”、语音、历史阅读、课程路径和可控收费；发布开源协议、技术规范与第一份实验结果。个人用户数据不进入开源仓库。

## 15. 推荐代码库结构

以下为规划示意。已存在的文档、词汇和约束沿用当前仓库路径。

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

### 给 Codex 的首个任务合同（用于开发，不代表已构建）

> Build a portable AMO knowledge pipeline based on the existing v0.1 ontology. Implement a read-only public runtime, a separately authorized editorial pipeline, and a reproducible JSON-LD export. Do not couple canonical knowledge to provider-specific vector stores or conversation memory. Implement an AMO Compiler which produces a minimal, provenance-bearing KnowledgePacket for the DeepSeek adapter. Add SHACL validation, source-anchor integrity tests, model-switch integration tests, and evaluations for attribution and semantic drift. Never publish model-generated atoms without explicit review approval. Keep secrets and reader data out of the public repository.

## 16. 技术决策与开放问题

- 是否把 RDF triple store 引入主线？当前 **否**；先用 Git 标准 RDF + PostgreSQL 投影，规模上来后再评估 SPARQL endpoint。
- 是否用 OpenAI File Search？作者端可选择，**但不得成为迁移唯一渠道**。
- 是否统一 prompt？统一的是 KnowledgePacket 和 AnswerResult 语义契约，具体 prompt 由适配器按模型特点优化。
- 是否先 fine-tune DeepSeek？**否**。先测试没有微调的知识编译+RAG；当特定表达风格被证明是瓶颈时再考虑，微调不应成为知识唯一载体。
- 是否需要同时用三个模型运营？**不需要**。先低成本模型加一个高级回退选项，其他仅在兼容性测试中使用。
- 是否可以公开所有文章？由版权及作者授权决定。开源本体、工具与公开知识原子可以先于完整资料发布。

## 17. 核心结论

**知识建设、知识编译、知识传播应被视为三种不同的工作。** OpenAI 与 Codex 可以提升昂贵知识工程的生产率，AMO 使知识独立于语言模型成为长期资产，DeepSeek 可以在后端以较低推理成本执行多受众表达。其成功条件并不是“低成本模型必须像顶级模型一样聪明”，而是：运行时获得一个经过审校、语境完整、必要证据和反例可定位的 KnowledgePacket，并且有可靠的降级与核验机制。

这条路线把技术人类学研究转化为可以持续迭代、跨模型迁移、个性化传播的开放 Agentic Media 基础设施。真正需要通过实验回答的问题是：这种结构化知识工程，相比普通 RAG 是否在**每次合格回答的总成本**、**观点忠实度**、**知识引用可靠性**三个维度上同时得到提升。

---

## 参考资料与技术基线（访问时间：2026-12-15）

1. [AMO v0.1《开放技术规范》](AMO_Open_Technical_Spec_v0.1.md)（本项目初版）。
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
