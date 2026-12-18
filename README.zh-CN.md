# Agentic Media Ontology (AMO) — 开放规范与参考示例 v0.1

[English](README.md) · [中文技术规范](docs/AMO_Open_Technical_Spec_v0.1.md) · [英文技术规范](docs/AMO_Open_Technical_Spec_v0.1.en.md)

**规范作者**　Dr. Chun Xia

本项目提供一份供公开讨论的技术规范草案和一组可运行的参考示例。第 6 节以“生产力棘轮”为例，说明为什么提高劳动生产率未必能增加个人可自主支配的时间，以及制度与组织安排如何影响这一结果。

## 技术人类学 · 省下的时间去哪儿了？

**[下载浏览器演示版（ZIP）](https://raw.githubusercontent.com/chunrayxia/agentic-media/main/book/Agentic-Book.zip)** · [构建说明](book/README.md)

解压后用浏览器打开 **Agentic-Book.html**，点击右上角的“中文”即可阅读。切换通用、工程师、家长或学生视角，点击 A027 或 A028 查看原子、限定条件、论据和模拟来源。演示仅含一章，使用本地关键词匹配与预设回答，无需登录、安装或 API 密钥。

## AMO v0.2 系统架构讨论稿

[知识工厂与 Agentic Media 运行时](docs/AMO_v0.2_Knowledge_Factory_and_Media_Runtime.md) · [English translation](docs/AMO_v0.2_Knowledge_Factory_and_Media_Runtime.en.md)

本稿说明如何把研究资料整理为可审核的思想原子，再为不同读者生成可追溯的回答。v0.1 仍是本体语义规范和可运行参考示例的版本。编译器与命令行阅读工具已有原型，托管服务仍处于设计阶段。

## 从读者问题到可追溯回答

[运行指南](docs/runtime.md) · [回答与引用示例](examples/answer-productivity.json) · [DeepSeek 适配器](runtime/deepseek.py) · [回答核验器](runtime/verifier.py)

在项目根目录的 Python 3.12 虚拟环境中运行以下命令。

```sh
python -m pip install -r requirements.txt
python -m runtime --demo --language zh-Hans --audience parent "生产率提高为什么不一定增加自由时间？"
```

离线模式调用编译器并展示预先编写的回答，示例来源尚未核实。使用 DeepSeek 时需另备已审核的公开图谱、授权清单和 API 密钥。程序先检查引用，再由同一模型复核语义。未通过检查的回答不会展示。

## 试用 AMO 编译器

[使用指南](docs/compiler.md) · [示例知识包](examples/packet-productivity.json) · [Python 源码](scripts/compile_packet.py)

在仓库根目录使用 Python 3.12 虚拟环境运行以下命令，无需 API 密钥。

```sh
python -m pip install -r requirements.txt
python -m scripts.compile_packet --demo --language zh-Hans --audience parent "生产率提高为什么不一定增加自由时间？"
```

原型将 A027、限定它的 A028、正反论据和来源定位编译为 JSON 知识包。示例来源尚未核实，严格模式会拒绝该草稿。演示模式仅供查看，不会调用模型生成回答。

## 参考文件

- [OWL/RDFS 本体词汇](ontology/amo.ttl) 与 [SHACL 约束](shapes/amo-shapes.ttl)
- 同一组示例数据的 [JSON-LD](examples/atom-productivity.jsonld) 和 [Turtle](examples/atom-productivity.ttl) 表示，包含两个思想原子、限定关系、命题、支持与挑战性资料、来源和概念
- [SPARQL 查询](queries/qualifications.rq)，用于查看 A028 如何限定 A027
- [验证与导出脚本](scripts/check_graph.py)、[参考包测试](tests/test_reference_kit.py)与[回归测试](tests/test_portability.py)
- [旧版示例的迁移说明](docs/reference-kit.md)

## 本地验证

在项目根目录中使用 Python 3.12 虚拟环境运行以下命令。

```bash
python -m pip install -r requirements.txt
python scripts/check_graph.py
python -m unittest discover -s tests -v
```

脚本执行 SHACL 验证并检查两种格式的图是否等价。当前示例包含 2 个思想原子和 49 条 RDF 三元组。修改 JSON-LD 后，可运行 `python scripts/check_graph.py --export` 重新生成 Turtle 文件。

所有 `https://example.org/amo/` 标识符均为占位符。正式部署前应换用项目控制的持久域名，并配置重定向和内容协商。示例中的作者身份与来源定位均为模拟元数据。结构验证通过不能证明命题为真。

## 状态与许可

v0.1 为讨论稿。规范、项目文档和原创示例数据采用 CC BY 4.0。本体、SHACL 约束、查询与软件采用 Apache 2.0。详见[许可说明](LICENSE.md)。
