# Agentic Media Ontology (AMO)

[Read in English](AMO_Open_Technical_Spec_v0.1.en.md)

## 一种基于思想原子的、模型无关的开放知识工程体系

**作者**　Dr. Chun Xia

**公开技术规范草案 · Version 0.1.0 · 2026-12-15**  
**发起背景：** Renaissance 2.0、Humanity AI 与 Agentic Media 思想体系的知识表达与传播。  
**规范状态：** Discussion Draft / Request for Comments（尚非正式标准；需进一步社区评审与实验验证）。  
**许可：** 本规范、项目文档和原创示例数据采用 CC BY 4.0。本体、SHACL 约束、查询与软件采用 Apache 2.0。详见[许可范围](../LICENSE.md)。

---

## 摘要

Agentic Media 的目的不是把长文切片后交给大模型重新写作，而是把思想组织成具有可辨识身份、精确定义、适用范围、论证关系、来源、反例和版本的可迁移知识单元，使人和不同 AI 模型能够在可追溯的约束下，对这些单元进行检索、解释、组合、辩论和个性化传播。

本规范提出 **Agentic Media Ontology（AMO）**：一种基于 W3C 开放语义技术的思想知识工程表达体系。其语义骨架采用 RDF 1.1、OWL 2 和 SKOS；采用 JSON-LD 1.1 和 Turtle 表示与交换；用 PROV-O 表达来源与演化；通过 SHACL 验证结构；采用可独立替换的大模型适配层完成自然语言呈现。W3C 的 RDF 1.2、SHACL 1.2 在本草案发布时尚处于新标准推进阶段，因此不设为基础兼容性要求。

AMO 试图解决两个可分别测量的工程问题。第一，结构、语境和证据约束能否减少大模型误引、错引、错误泛化和把作者观点说成事实等知识性幻觉。第二，知识资产能否脱离单一模型、单一云厂商与单一向量索引，迁移到低成本云端模型以及个人本地模型，且保留尽可能一致的命题、边界、引用和问答质量。

本规范强调：**Ontology 不能自动保证命题为真，模型迁移也不保证回答质量相同。** 它规定的是知识可交换、可审查、可追溯的契约，而不是预先承诺效果。效果须通过公开基准测试验证。

**关键词：** Ontology；思想原子；RDF；OWL；SKOS；PROV-O；SHACL；模型可迁移性；知识主权；Agentic Media；Humanity AI。

## 1. 背景：从2000年代的知识工程到生成式AI

2000年代后期，Semantic Web、Ontology 与当时常被称为“Web 3.0”的语义网络构想，试图通过机器可读的词汇和关系，使计算机不仅检索字符串，也能对概念与语义进行处理。这与后来以区块链为核心的 Web3 叙事并非同一个技术运动。

知识工程的瓶颈不在于缺少形式语言，而在于知识获取、人工标注、跨领域本体协商、持续更新与质量控制的成本。人工建库往往赶不上知识演化，且不同机构存在术语、视角和权威上的分歧。OWL、RDF、SKOS 等技术本身仍然具有长期价值。

LLM 为这一难题提供了新的自动化手段：从文章、报告、访谈和对话中提取候选概念与命题，识别可能的关系、例证和歧义，并生成不同受众可理解的自然语言。但 LLM 同样会捏造引用、混同个人体验与客观事实、脱离原文扩大论断的适用范围。因而新方案不是简单让 LLM 自行建立知识图谱，而是 **模型辅助提取 + 开放本体约束 + 可核验证据 + 人工治理**。

在 Renaissance 2.0 的长期写作实践中，早期提出的“约50个思想原子”是便于人阅读和收听的篇章单元；后续文章又可以拆分出更多可重组命题。这启发我们将“人可读的故事单元”和“机器可审查的最小命题”分开建模，而不牺牲二者的联系。

## 2. 设计目标、非目标与核心原则

### 2.1 两个主要目标

**G1：提高知识准确性与可追溯性。** 回答中的实质断言尽量映射到已审核的 Claim 与 Evidence；提供来源、反证、适用条件、作者归属与版本；对于无法支持的结论保持不确定或拒绝作确定性陈述。

**G2：实现供应商中立的知识迁移。** 知识的逻辑身份、语义关系、来源和权利信息以开放格式表示。向量嵌入、提示词、模型路由与运行时缓存仅属于可再生的派生资产，不是唯一的知识真源。

### 2.2 衍生目标

支持多语种、读者分层、故事化呈现、问答与语音；支持离线知识库；支持知识的持续演化、审计和开放共建；支持将思想原子重组成可阅读的文章、课程、播客、问答或研究导图。

### 2.3 非目标

本规范不承诺自动证明原创哲学、伦理判断、禅修体验或社会预测的真实性；不以某一个知识体系取代学术讨论；不将所有自然语言意义还原成精确的一阶逻辑；不把向量相似度当成推理证明；也不预设某个大模型的商业 API 永远可用。

### 2.4 九项设计原则

**P1. 知识资产与生成模型分离。** Ontology 与已审阅的实例数据为唯一权威知识母体，模型生成结果不自动写回。

**P2. 把“观点是什么”与“观点为何成立”分开。** Claim、Evidence、Source、Interpretation、Counterexample 是不同实体。

**P3. 观点具有适用边界。** 没有适用条件的绝对化扩写属于高风险操作。

**P4. 来源优先，引用可复核。** 重要断言要能定位到原文、段落、页码或时间戳，而不只是给出某个网站首页。

**P5. 观点与事实不混淆。** 经验事实、解释框架、伦理规范、预测性假说、第一人称体验、类比、术语定义分别标注。

**P6. 反例与异议是知识资产。** 一旦公开，挑战性资料和未决分歧不得为了让答案显得一致而被隐藏。

**P7. 机器可以建议，人类负责治理。** 机器提取与验证格式，作者/审稿人确认意义、证据与重要关系。

**P8. 开放结构不等于开放私人数据。** Ontology、独立授权的知识内容可公开，用户画像、个人对话与授权不明素材不得默认公开。

**P9. 表达可以个性化，核心命题不可偷换。** 面向儿童、工程师或学者的版本允许不同语言与案例，但不得无提示地改变主张的真值条件、出处和适用范围。

## 3. 分层知识模型：从原子到故事

### 3.1 四层结构

1. **Concept（概念）**：一个有身份、定义、同义名称及语义关联的概念，例如“心力劳动”“生产力棘轮”“时间主权”“黑领”“个人智能体”。概念本身不是关于世界的完整主张。
2. **Claim（命题）**：在明确语境下可以被理解、质疑、支持或证伪的陈述，例如“劳动生产率提高并不必然增加个人可自主支配的时间”。这才是机器可检查的原子核心。
3. **ThoughtAtom（思想原子）**：封装一个中心 Claim，连同概念、条件、论据、反例、作者、来源、状态与版本，形成可持久引用的最小思想知识对象。一个 ThoughtAtom 的中心 Claim 必须恰好一个；一个主题可以分解为多个 ThoughtAtom。
4. **MediaUnit（叙事/教学单元）**：把若干 ThoughtAtom 与故事、引子、类比、论证、问题、读者练习组织成面向某类受众的阅读或听觉单元。它可以长达一篇约2,800–3,600字的故事章节，也可以是30秒短视频，不能与单命题原子混为一谈。

这种划分保留了早期“一个思想原子对应一个故事、一个问题和一段论证”的传播设计，同时使形式化检验能够从“单命题”开始，避免把多段思想强行当作一个逻辑对象。

### 3.2 本体核心类

| 类 | 职责 | 典型信息 |
|---|---|---|
| `amo:Concept`（实现时复用 `skos:Concept`） | 可共享词义及分类 | 定义、同义词、上位/相关概念、多语种名称 |
| `amo:ThoughtAtom` | 一个可引用的原子知识对象 | 永久 ID、核心命题、概念、状态、版本 |
| `amo:Claim` | 单一主张 | 文本、类别、适用范围、时空范围、限定条件 |
| `amo:Evidence` | 支持或挑战某个命题的材料 | 证据文本、证据类型、定位、可靠性说明 |
| `amo:Source` | 可溯源的原始资料 | 作者、标题、URI、出版日期、定位、许可 |
| `amo:RelationAssertion` | 可质疑、可审核的原子间语义关系 | 主语、谓语、宾语、理由、审稿状态 |
| `amo:MediaUnit` | 可播放、可阅读的传播单元 | 所用原子、受众、难度、媒体类型 |
| `amo:AudienceProfile` | 可选、受保护的读者偏好 | 背景、理解进度、表达偏好、授权范围 |
| `amo:ReviewActivity`（扩展） | 人或机器对知识的编辑和审核活动 | 提议、审查、决议、版本差异、时间戳 |

核心规范 v0.1 必须实现前七类及其约束；AudienceProfile、ReviewActivity 可作为独立扩展。数据样例与本体文件见参考实现。

### 3.3 命题类别（必填）

| 类别 | 例子 | 系统呈现纪律 |
|---|---|---|
| `Empirical`：经验事实 | 某项研究报告某一结果 | 需要可核查来源及测量/研究范围 |
| `Interpretive`：理论解释 | “生产力棘轮”作为组织机制解释 | 必须注明理论地位、适用条件及竞争解释 |
| `Normative`：规范主张 | “技术应服务人的幸福” | 明示价值立场，不能伪装成经验事实 |
| `Hypothetical`：预测/假说 | “未来一些心力劳动服务可能出现非货币交换” | 标注未验证及预测条件 |
| `Experiential`：第一人称体验 | 作者对禅修中某种身体感受的报告 | 归属报告人，禁止直接上升为普遍物理定律 |
| `Analogical`：类比模型 | “禅修是升级人的 OS” | 明示是教学类比，不等于工程测量结果 |
| `Definitional`：概念定义 | “黑领是对 AI 权力进行判断和监督的角色” | 明示定义来源与版本，支持不同学派定义共存 |

尤其在涉及哲学、灵修和社会科学的跨领域写作中，类别是保障思想准确性的关键元数据。同一个故事可以包含不同类别的 Claim，不能依靠一段整体“信心分数”代替逐项区分。

### 3.4 语义关系

首先定义极少数核心关系：

- `Supports`：A 为 B 提供一条论证支持，但不代表逻辑上必然推出 B。
- `Challenges`：A 质疑 B 的论证、条件或结论，不必然意味着两者形式逻辑矛盾。
- `Qualifies`：A 缩小或说明 B 的适用范围。
- `Extends`：A 在 B 的基础上提出更广的论述。
- `DependsOn`：理解或论证 A 需要先处理 B。
- `Illustrates`：A 为 B 提供直观例子。
- `AnalogousTo`：A 与 B 存在限定维度的类比，不表示等价或因果。

所有重要关系都要成为带有来源、解释和审核状态的 `RelationAssertion`，而不是仅存一条裸的 `A → supports → B`。初版避免将“支持”“挑战”“扩展”等关系声明为传递属性（transitive property），因为 A 支持 B 且 B 支持 C，不意味着 A 必然支持 C。避免默认使用 `owl:sameAs` 连接意义相近但并不完全相同的概念；跨本体近似概念更适合 `skos:closeMatch`。

### 3.5 适用范围 Scope

重要命题至少有一条适用范围说明，包括适用对象、时间、地区、社会制度、假设前提和不适用条件中的适用部分。Scope 不能只是出于形式而写“通常如此”。复杂情况下可逐步引入机器可读取的 `Context` 和结构化条件，如 `population`、`jurisdiction`、`temporalCoverage`、`assumptions`、`exclusions`。第一版保留人类可读 `scopeNote`，将结构化语义约束作为扩展。

## 4. 开放标准与互操作性

本规范不发明新语义基础语言，而是在成熟标准之上定义小型领域词汇：

| 层次 | 采用的标准/技术 | 状态与用途 |
|---|---|---|
| 图数据抽象 | RDF 1.1 | 稳定基础：主体—谓语—客体，支持命名图和数据集 |
| 本体语义 | OWL 2 / RDFS | 类、属性、定义、有限语义推理 |
| 概念体系 | SKOS | 多语种术语、上位/下位、关联、映射 |
| 交换格式 | JSON-LD 1.1 / Turtle / N-Quads | JSON 开发体验；可移植标准图交换；分图和版本留存 |
| 来源与归属 | PROV-O、Dublin Core Terms | 谁提出、从何生成、何时改变、作者归属 |
| 验证 | SHACL Core 1.0 | 结构、基数、受控词汇、基本数据类型约束 |
| 查询 | SPARQL 1.1 | 可替换图存储的查询契约 |
| 目录/版本 | DCAT 3（可选） | 数据集发布、版本、分发格式描述 |
| 内容权利 | SPDX 标识符、CC 许可证；ODRL（可选） | 机器可读许可信息；复杂再使用条件 |

截至 2026-12-15，RDF 1.2 处于 Candidate Recommendation Draft，SHACL 1.2 Core 仍为 Working Draft。设计应兼容相关演进，但不要让当下尚未普遍实现的新语法成为首版强制要求。RDF 1.2 的 triple terms 有助于描述语句级元数据，不过本规范首版通过 `RelationAssertion` 与 PROV-O 解决，这样在 RDF 1.1 环境仍可实现。

**标准的分工尤为重要：** OWL 在开放世界假设下进行语义建模和推理；SHACL 用来检查一条原子是否缺少必须的字段。SHACL 能告诉我们“一个原子未提供出处”，却不能据此证明“出处是真的”；OWL 能告诉我们已声明的关系会怎样产生逻辑后果，却不能独立评价历史解释或经验报告的真实性。

## 5. 身份、版本与发布格式

### 5.1 持久身份

正式部署必须使用项目可控制的 HTTPS IRI，例如：

```text
https://knowledge.example.net/amo/id/atom/A027
https://knowledge.example.net/amo/id/claim/C027
https://knowledge.example.net/amo/id/concept/time-sovereignty
https://knowledge.example.net/amo/id/source/S015
```

以上是**示意域名**，并不指向已存在的服务。参考代码使用 `https://example.org/amo/`，发布前应整体替换为真实持久命名空间。永久 ID 不应含模型名称、embedding 版本或数据库自增 ID；概念改名不必更换 ID，概念意义发生不可兼容变化时应铸造新 ID 并建立迁移关系。

### 5.2 版本契约

- 一个 Atom 的**稳定身份 IRI** 表达“这是哪一个思想”，不会因润色而变；每次不可变修订另有 Revision IRI。
- 数据集发布应记录 `schemaVersion`、`datasetVersion`、`releasedAt`、内容 SHA-256 摘要与依赖词汇版本。
- 修订分为编辑性修改、补充证据、修改限定条件、改变中心命题。最后一种通常应新建 ID，避免旧引用暗中改变意义。
- 旧修订不可物理覆盖。提供可追踪的 supersedes / wasRevisionOf 关系、差异与原因。
- 读者获得的解释应可还原当时所用的数据集版本和原子版本。

### 5.3 存储与交换

推荐以 Git 管理权威版本，采用 JSON-LD / Turtle 为标准可读导出，采用 N-Quads 保存命名图和不同来源/发布快照。Postgres、RDF graph store、对象存储、OpenAI 或其他向量索引皆可作为物理实现，但任何单一专有数据库都不应成为唯一导出途径。

最小公开发布包应包含：Ontology TTL、SHACL shapes、JSON-LD 数据、可寻址原文目录与出处指针、版本 manifest、开放许可元数据、样例查询、验证脚本与兼容性测试。

## 6. 规范化实例：生产力棘轮

假设原子 A027 的中心命题是：

> 劳动生产率提高，并不必然增加个人可自主支配的时间。

其分类是 `Interpretive`，而不是直接标成一条已经通过实验普遍证明的统计定律。其适用范围为：制度、组织考核与收益分配可能影响效率收益最终被转化为何种结果。

一个支持性论证是：效率提高后，组织可能提高任务要求；一个挑战性限定是：在某些工时规则和收益分配条件下，效率提高也可能增加个人闲暇。后者不应被系统忽略，它实际说明原命题说的是“不必然”，不是“永远不会”。

完整机器可读示例见 `examples/atom-productivity.jsonld`，包括两个 ThoughtAtom（A027 与 A028）、可审查的 `Qualifies` 关系实例、来源和支持/挑战性资料。下面仅摘取其中一个 Claim：

```json
{
  "@id": "id:claim/C027",
  "@type": "amo:Claim",
  "amo:claimText": {"@value": "劳动生产率提高，并不必然增加个人可自主支配的时间。", "@language": "zh-Hans"},
  "amo:claimKind": {"@id": "amo:Interpretive"},
  "amo:scopeNote": {"@value": "这不是声称所有组织中的闲暇时间都会减少。", "@language": "zh-Hans"},
  "amo:supportedBy": {"@id": "id:evidence/argument-001"},
  "amo:challengedBy": {"@id": "id:evidence/qualification-001"}
}
```

这个片段展示对象结构；独立解析时需使用示例文件的 JSON-LD `@context`，还需要整合 Source、Evidence 和 ThoughtAtom 才构成规范记录。演示用来源并非已核实的外部文献，因此原子状态是 **Draft**，不得在产品中展示为“事实已经验证”。

## 7. 知识生成与治理流水线

**Step 1 — Source ingestion：** 接收原文、PDF、音频转录、访谈或研究资料；记录作者、日期、URI、原文段落位置、版权和完整性摘要。保留原始内容，避免因重新拆分失真。

**Step 2 — Candidate extraction：** 用 LLM 提出候选概念、命题、前提、证据、案例、反例和关联；每个候选都应附可追踪的原文定位，不允许模型自行补齐不存在的资料。

**Step 3 — Atomization：** 把一个包含多项主张的候选拆为数个原子；为每项原子提出 `claimKind`、scope、与其他原子的关系；发现歧义时保留问题供作者判断。

**Step 4 — Normalization：** 同义词映射到 SKOS Concept；检查 ID、语义重复、近义但非同义关系、潜在冲突和语义循环；不要仅凭向量相似度自动合并两个思想。

**Step 5 — Validation：** JSON Schema 或基本 JSON-LD 解析 → RDF 解析 → SHACL Core 约束 → 关系类型/来源/版权/版本规则 → 可选 OWL 推理与一致性检查。

**Step 6 — Human review：** 作者/审稿人确认中心思想、语境、归属和证据性质；重要关系必须可解释；审核意见成为可追溯记录。

**Step 7 — Publish：** 保存审核通过的不可变版本，生成机器可读数据包与人类可读知识页；派生向量索引与缓存；生成签名或哈希 manifest。

**Step 8 — Feedback and evolution：** 读者可以提出异议和新资料，进入待审研究区；机器可以提出修订建议但不得自动更改 canonical corpus；版本更新后保持旧引用可访问。

状态机建议：`Draft → Reviewed → Published`；发现明显问题时允许进入 `Disputed`，旧知识由 `Deprecated` 指向后继版本。任何状态变化均记录执行人、时间和理由。

## 8. 运行时：Ontology-grounded Generation

请求处理采用确定性结构化过程与大模型语言生成分离：

```text
读者问题 + 可选读者画像
           ↓
意图识别、问题类型、安全与权限校验
           ↓
查找 Concept / Claim / ThoughtAtom（词汇、图查询、全文、向量召回）
           ↓
检索 Source、Evidence、Counterevidence、Scope、Revision
           ↓
结构约束检查与证据充分性门槛
           ↓
生成 Answer Plan（选哪些原子、哪项结论可说/不可说）
           ↓
Model Adapter → 任意兼容云模型或本地模型
           ↓
逐条核验关键断言 + 引用定位 + 越界检查
           ↓
文本 / 语音 / 课程 / 文章
```

### 8.1 模型边界

只向 LLM 提供本次所需的一小包 `EvidenceBundle`，包含 atom ID、版本、中心命题、scope、证据片段、反例、作者归属与来源定位；不要把全部知识图谱塞进长 prompt。要定义统一 `AnswerPlan` / `AnswerResult` JSON Schema，便于替换供应商 SDK。

### 8.2 生成规则

- 回答的核心知识断言必须标明原子 ID，重要引用必须对应实际 Source Locator。
- 当 `claimKind=Normative`，系统说“作者主张”；当 `Experiential`，说“作者报告自己的体验”；当 `Hypothetical`，说“作者提出一种可能性”。
- 若检索到挑战性证据和限定条件，解释应包含它们；不得用宏大论述掩盖适用边界。
- 禁止生成假的原文引号、页码、DOI、研究年份与人物归属。
- 对证据不足的事实问题，明确表示知识库不足；可在用户允许时启用外部搜索，并严格区分外部事实和原有思想母体。
- 对读者重写只能改变案例、篇幅、术语及讲述顺序，不得暗中改变核心命题。

### 8.3 回答可追溯性

每次生成应保留一个机器可读 `AnswerTrace`：request ID、使用的知识包版本、atom IDs、模型标识、检索方法、引用定位、验证结果、可选预算开销。隐私数据和用户画像应与公共思想库严格隔离，并遵循留存与删除策略。

## 9. 检索：Graph + Text + Vector，不用三选一

Ontology 不应替代语义检索；RAG 也不应代替事实结构。推荐三个并行的检索面：

**Symbolic retrieval**：通过 Concept、Claim 分类、Scope 与 RelationAssertion 做结构化检索；发现前提、依赖、反例、同义词和论证链。

**Lexical retrieval**：通过 BM25 或全文索引查找人名、专名、文章、特定术语和原文定位。

**Semantic retrieval**：通过 embedding 和向量搜索寻找不同用语下的相关段落与问题。向量结果是候选相关性，不是“该观点被支持”的证明。

查询策略：先进行范围过滤与权限过滤，再召回多个候选，最后根据关系、出处及证据质量重排。以单一 Vector DB 保存所有内容，既难审计知识质量，也难迁移语义关系；以单一 Graph DB 排斥非结构化文本，又会损失故事和表达的丰富性。

## 10. 模型迁移与低成本运行

### 10.1 哪些资产可迁移

| 资产 | 是否应可直接迁移 | 备注 |
|---|---|---|
| Ontology/Shapes/Claim/Source/关系 | 是，规范级硬要求 | RDF / JSON-LD / TTL / N-Quads |
| 原文和引用定位 | 在授权范围内应可迁移 | 保持原文不变与内容哈希 |
| 用户画像与对话 | 在用户授权下导出/删除 | 不属于公共语义图谱 |
| Vector embeddings | 不要求跨模型通用 | 通常应在新 embedding 模型上重建 |
| 供应商 prompt 与工具调用格式 | 不保证兼容 | 由 Model Adapter 翻译 |
| KV cache、隐状态、私有模型 Memory | 不可视为通用资产 | 不得成为知识唯一保存方式 |

### 10.2 模型无关接口

一个实现应抽象出至少四个接口：`KnowledgeStore.query`、`EvidenceResolver.resolve`、`ModelAdapter.generate`、`AnswerVerifier.verify`。上层 Agentic Media Web/Voice 产品不得直接依赖任一模型提供商专用的向量库结构或记忆状态。

```text
KnowledgeStore  ←→ RDF/SQL/Graph implementation
EvidenceResolver ←→ file/object/full-text retrieval
ModelAdapter     ←→ flagship LLM / budget LLM / local LLM
AnswerVerifier   ←→ SHACL + citation checks + claim checks
```

### 10.3 三档运行方式

**Research mode：** 使用高能力模型进行候选抽取、跨章节结构建模、难题解释与冲突分析；写入 canonical graph 需要独立审核。

**Production mode：** 采用廉价模型负责常见问答、改写、故事化和教学；复杂推理、来源冲突、低置信证据或重要知识更新才升级到更强模型。

**Local mode：** 使用打包后的 RDF/SQLite 数据、离线全文与向量索引、本地推理引擎和简化验证器，不依赖联网访问。具体支持能力受本地模型大小、语言能力和硬件约束限制，不能凭成本便宜推断质量等同头部模型。

成本控制原则：尽量让知识提取与人工审核一次完成、多次复用；控制每轮引用的原子数量；对稳定的叙事片段进行版本化缓存；使用小模型先做意图识别；复杂请求按需升级；固定样本同时测量延迟、质量和每次合格回答成本。不能只比较 token 单价，因为本地运行还包括内存、设备、功耗、量化质量和维护成本。

## 11. 个人 Memory 与知识母体必须分开

AMO 区分：

1. **Canonical Knowledge**：可审阅、版本化、公开传播的思想资产；任何会话不能直接更改。
2. **Reader Profile**：用户授权保存的年龄段、知识背景、兴趣、表达偏好和学习进度；应最小化收集、支持删除、不得默认共享。
3. **Conversation State**：当前对话中的目标、先前解释、未解决追问和情境；设置留存期限。
4. **Semantic Retrieval Index**：用于找到相关知识与旧对话的派生索引，可重建，不等于知识本身。

针对儿童教育，应默认少采集个人资料、支持监护人管理，并将教育适配与对儿童进行不可见画像明确区分。思想母体公开，不意味着用户阅读记录公开。

## 12. 开放发布、版权与知识治理

### 12.1 开源对象分层

建议公开软件、Ontology、Shacl Shapes、规范、可独立授权的 ThoughtAtom、抽象关系、样例和基准数据。文章全文、音频、图片、研究论文与访谈片段只能在合法授权范围内再分发。许可资料须能跟随源文件和派生作品迁移。

本项目的许可分工见[许可说明](../LICENSE.md)。第三方资料仍受其原有许可约束。复杂使用条件可附 ODRL，但首版不需要自行发明复杂的权利表达语言。

### 12.2 社区贡献

社区 PR 可以添加 Source、修正引用、提出反例、修改概念释义或新增原子；未经审核不得替代作者原意。应明确区分“原作者观点”“社区反对观点”“参考资料事实”和“模型自动建议”。允许独立 fork，并以稳定 URI、版本和原始归属保留思想来源。

### 12.3 治理机制

建议设置三种权限：提议者、审阅者、发布维护者；高争议命题进行双人复核。每条重大修改有可公开的 change rationale 和 issue 讨论记录。最需要保护的不是结论永不改变，而是变化能够追溯、争议可以进入体系。

## 13. 验证与研究方法：是否真的减少幻觉？

该技术的核心效果目前是 **待实验假说**。不能因为采用了 Ontology，就宣称幻觉已下降某个百分比。推荐 A/B/C 三组可重复实验：

| 组别 | 系统 |
|---|---|
| A — 基线 | 相同模型 + 普通长文切片 RAG |
| B — 来源增强 | 相同模型 + ThoughtAtom + Claim + Source + Evidence |
| C — 完整 AMO | 相同模型 + B + Scope + RelationAssertion + Counterevidence + SHACL / 输出核验 |

控制变量包括：同一个基础模型、同一个源文档集合、相近检索预算、相同问题与裁判准则。另设不同模型和本地部署的迁移实验，不能把模型能力差异误当 Ontology 的独立收益。

建议构建不少于 100 道经专家审阅的测试问题，覆盖事实出处、观点归属、适用条件、反例、跨领域类比、第一人称体验与科学主张的区分、长链问答、无法回答的问题、儿童版改写、跨模型迁移。重点指标如下：

- **Attribution accuracy**：模型是否正确区分作者观点、外部证据、第一人称体验与学术共识。
- **Unsupported-claim rate**：回答中缺少足够证据或被错误引用支持的断言比例。
- **Scope violation rate**：超出源命题适用边界的错误泛化比例。
- **Citation precision / locator validity**：所引资料是否真实存在，是否支持紧邻断言，位置是否正确。
- **Counterevidence recall**：问题涉及争议时是否识别并合理呈现重要反证。
- **Semantic fidelity**：改写或更换模型后是否保留命题的实质含义。
- **Portability pass rate**：导出/导入后本体、命题、关系、权限及出处是否保持一致。
- **Qualified-answer cost**：每条通过质量门槛的回答所需总成本、延迟与维护成本。

报告应公开失败案例、问题样本、评审协议与统计不确定性。幻觉指标与拒答率需要一起报告，否则系统可以通过“全部不回答”虚假提高准确性。

## 14. 最小可行实施（Codex 开发）

**Phase 0 — Vocabulary freeze（第一个可验证交付物）**：确定 7 类核心对象、7 类命题类型、7 类关系、持久 ID 策略、SHACL 基本规则；把本体版本作为接口契约发布。

**Phase 1 — Curated seed corpus**：从 Renaissance 2.0 / Humanity AI / Agentic Media 现有文本中提取约 20 条由人工审阅的核心命题，不与此前约 50 个篇章级叙事单元混淆；收集反证、适用边界和原文定位。

**Phase 2 — Schema/CI**：实现 JSON-LD → RDF → SHACL → publication manifest 的可重复流水线；用 Git PR 审核所有中心命题变更。

**Phase 3 — One-question, three-model demo**：同一道题，分别由强模型、低成本模型、本地模型基于同一证据包回答；检查原子引用与观点忠实度，度量合格回答成本。

**Phase 4 — Reader interface**：提供“给工程师解释”“给 15 岁学生解释”“给家长解释”“追问证据与反例”四种入口；先验证文本产品，再接语音与支付。

**Phase 5 — Open research release**：公开规范、基准、样例、结果、权利信息与社区贡献指南；允许第三方独立实现兼容导入与本地运行。

第一版无须先建设大型商业知识图谱产品，不必先建专门 Graph DB，也无需自己训练基础模型。关键工程考验是：**一个准确表达的思想能不能在模型更换、读者变更、媒介变更之后仍然保持可识别的原意和依据。**

## 15. 兼容性与验收标准

宣称“AMO v0.1 兼容”的实现至少须满足：

1. 能解析并导出符合 RDF 1.1 的 JSON-LD/Turtle；数据导出不得仅保留 embedding。
2. 每个 ThoughtAtom 有持久 ID、一个中心 Claim、一个以上 Concept、修订号与状态。
3. 每个 Claim 有分类、中心文本、适用范围与来源链接。
4. Evidence / Source 可以提供具体出处并标明挑战性资料；演示数据与经验证数据必须分开。
5. 重要关系可作为带解释与审核状态的 RelationAssertion 保存。
6. SHACL Core 校验失败时不得以无提示方式发布为 `Published`。
7. 至少一次跨存储（JSON-LD → RDF Turtle → JSON-LD 或同等 RDF 图）往返后，关键语义三元组集合不变。
8. 模型替换不得自动改变 canonical corpus，也不得令旧 ID 失效。
9. 生成文本至少在机器可读的 trace 中记录所用原子/版本/证据定位；能审查错误引用。
10. 可公开部分与个人/受限部分在权限和分发路径上分离。

若系统仅采用大模型提取摘要并写进向量库，却没有 Claim 分类、来源约束、可验证关系和标准导出，不应自称完整 AMO 实现。

## 16. 仍待研究的开放问题

思想原子的“最小粒度”如何在知识工程精度和读者理解成本之间取得平衡？价值判断与哲学命题如何表达相互竞争的前提而避免虚假的逻辑确定性？跨学派的语义映射应当在多大程度上人工审核？当作者后来修正观点时，旧版读者的解释是否应自动更新？怎样在不泄露隐私的前提下检验长期个人化学习？可以离线运行的开源模型在不同中文语义任务上，需要怎样的证据包与精简本体？这些问题可以作为公开社区研究议程。

## 17. 结语

早期 Semantic Web 希望让知识“机器可理解”，却受制于人类生产结构化知识的巨大成本。大模型把自然语言与形式化知识之间的转换成本降低了，但同时制造了新的风险：流畅的语言表达很容易掩盖来源、范围和真实性的缺失。

Agentic Media Ontology 提出一种互补路径：让 LLM 处理昂贵的语言工作，让开放知识工程维持思想的身份、约束、证据和历史。它不是要把人类思想压缩成冷冰冰的三元组，而是让思想在被重组、改写、讲述、传授、迁移时，不轻易失去原意。

**核心宣言：知识应由思想贡献者与使用者掌握，而不应被锁定在某一个模型的参数、某一家公司的 API 或某一种数据库里。机器可以不断更换，思想仍能被识别、质疑、继承和重新表达。**

---

## 参考标准与资料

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

### 附录 A. 推荐 Git 目录

```text
agentic-media/
  README.md
  docs/AMO_Open_Technical_Spec_v0.1.md
  ontology/amo.ttl
  shapes/amo-shapes.ttl
  examples/atom-productivity.jsonld
  sources/                 # 仅存获授权的原文或原文定位
  atoms/                   # 人工审核后的标准化知识包
  relations/               # 带论证理由的语义关系
  datasets/                # 机器可读发布快照与 manifest
  benchmarks/              # 跨模型质量测试
  scripts/check_graph.py
  tests/test_portability.py
  LICENSE.md
```

### 附录 B. 一个回答契约示例（说明性伪结构）

```json
{
  "question": "为什么生产率更高，人反而可能更忙？",
  "knowledge_version": "AMO-demo-0.1.0",
  "used_atoms": ["A027@0.1.0"],
  "claims": [
    {
      "text": "生产率提高不必然增加个人自主时间。",
      "type": "interpretation",
      "atom": "A027",
      "scope": "取决于工作组织与效率收益分配方式",
      "source_locators": ["DEMO-source-001:section-to-be-verified"]
    }
  ],
  "limitations": ["当前展示为作者论述，未附外部统计检验"],
  "model": "replaceable-vendor-model-id"
}
```

### 附录 C. 发布前必要检查

- 将所有 `example.org` 示例 URI 换为项目控制的正式持久 URI。
- 替换演示 Source 为实际原文和可靠定位，核查每个作者与版权声明。
- 由权利人决定许可证并加入正式许可证文件；区分代码、文本、第三方材料与私人数据。
- 跑完 RDF 解析、SHACL 验证、回归测试与跨模型 A/B/C 试验。
- 核查日期、规范状态与外部技术接口在正式发布日期是否变化。
- 将 Discussion Draft / v0.1 的身份保留在首次公开稿，避免误称已有完整产品或经过科学验证的技术标准。
