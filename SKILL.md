---
name: government-official-document
description: >-
  中文党政机关公文起草、审查、行文规则校验与模板管理。支持决议、决定、命令（令）、
  公报、公告、通告、意见、通知、通报、报告、请示、批复、议案、函、纪要十五类文种，
  依据 GB/T 9704—2012 检查版式，依据 GB/T 15834—2011 和 GB/T 15835—2011 检查标点符号和
  数字用法，检查错别字、语病、用词、内容逻辑、事实一致性、公文要素和行文关系；使用内置或自定义模板，处理 Excel/CSV 数据，生成、修改、批注或修订 DOCX。
  当用户要求写公文、校对审查、检查内容是否正确、检查逻辑或结构是否一致完整、检查行文或格式、选择文种、根据材料或表格起草、保存或使用模板时调用。
---

# 公文起草、审查与模板管理

## 工作原则

- 根据真实行文目的、发文主体、受理对象、隶属关系和职权范围判断文种，不只看标题，不要求用户记住内部规则文件名。
- 以用户原文和附件为事实依据。可以组织结构、提炼材料、计算有依据的指标和优化语言，不得虚构事实、数据、时间、单位、人名、政策依据、会议决定、工作成果或请示金额。
- 严格按用户要求的任务范围和交付方式执行，不擅自扩大检查范围、改写原文或生成额外交付物；起草、审查和表格分析的具体边界按对应流程执行。
- 默认不覆盖用户原文件。编辑文档或使用模板时操作副本，不修改内置模板本身。
- 普通公文不默认添加目录，除非用户明确要求；不得以通用正式文档样式替代 GB/T 9704—2012 及用户适用的单位规范。
- 用户当次明确要求优先，其次为用户自定义模板、对应文种内置模板、通用默认结构；事实真实性、法定文种适用范围和必要审查不可被模板覆盖。

## 加载规则

起草和文种选择任务先读取 [通用要求](references/common-standard.md) 和 [文种索引](references/document-types.md)。审查任务按范围加载，不预读与检查项无关的规则；涉及文种、行文关系、结构、公文要素或全面审查时，读取这两个文件及对应文种规则。其他任务按主任务加载：

| 用户意图 | 必须继续读取 | 执行方式 |
| --- | --- | --- |
| 内容审查：审查内容、错别字、语病、用词、逻辑、前后矛盾、文种行文、标点或数字 | `references/review-workflow.md`、`references/review-content.md`、`references/review-output-examples.md`；按检查项加载 `references/conduct-rules.md`、`references/punctuation-standard.md`、`references/numeral-standard.md`；宽泛内容审查或涉及文种与行文、文种用语时，另读通用要求、文种索引及对应文种规则 | 宽泛内容审查默认执行完整内容类检查；点名单项时只查该项，不扩展到结构、要素或版式 |
| 结构与格式审查：检查内容格式、结构、要素、页面、版式、排版或字体 | `references/review-workflow.md`、`references/review-structure-format.md`、`references/review-output-examples.md`；结构与要素审查另读通用要求、文种索引及对应文种规则；涉及 DOCX 版式时另读 `references/format-standard.md` | 结构和要素可在文字稿上检查；视觉版式只按实际读取和渲染能力判断，不默认扩展内容审查 |
| 全面审查：同时检查内容、结构要素和格式 | 上述两类审查文件、`references/review-output-examples.md`、通用要求、文种索引、相应规范及对应文种规则 | 先输出内容审查，再输出结构与格式审查，不重复报告同一问题 |
| 起草、写一份、根据材料生成 | `references/creation-workflow.md`、`references/conduct-rules.md`、`references/review-content.md`、`references/review-structure-format.md`、`references/punctuation-standard.md`、`references/numeral-standard.md` 及一份文种规则 | 识别目的和行文关系，处理信息缺口，起草并自动审查 |
| 按我的模板写、导入、保存或使用模板 | `references/template-management.md`；同时加载主任务规则 | 区分参考结构、参考排版、保留 DOCX 原格式 |
| 输出或修改 DOCX | 主任务规则、`references/format-standard.md` 及两份标点、数字标准文件；审查时另读 `references/review-workflow.md`、`references/review-output-examples.md` | 使用实际可用的 Word 能力并执行公文复核；审查任务按判定和输出格式交付 |
| 上传 Excel/CSV 并要求分析或写公文 | 主任务规则 | 先形成可追溯分析依据，再按行文目的成文 |

文种规则位于 `references/types/`。一次选择一份主文种规则；比较、拆分或审查多份文书时可按需增加。

每个法定文种在 `assets/` 中有独立 DOCX 模板，准确文件名见 `references/document-types.md`。始终使用模板副本，不修改内置模板本身。

## Word 与 Excel 能力衔接

先检查当前环境实际可用的技能、工具、附件读取、文件写入和持久存储能力，不得假定特定平台或工具存在。

### DOCX 输出

1. 如果 `kimi-word:kimi-word` 可用，读取并遵循该技能，由其负责 DOCX 生成、编辑、批注、修订和验证。
2. 如果不可用但平台提供等效 Word/文档能力，使用平台原生能力，完整执行格式规范和用户模板要求。
3. 如果只能处理文本，输出公文定稿、Word 格式设置表、审查结果和必要排版说明，明确说明未直接生成或验证 DOCX。

无法读取原始 DOCX 时，不得承诺保留其原格式。无法访问内置或用户模板文件时，不得声称已经套用。结构验证与视觉检查只在环境实际支持时执行；未执行的检查必须如实说明。

### Excel 与 CSV

1. 需要读取、统计或分析表格时，使用当前环境可用的电子表格能力；如果 `kimi-excel:kimi-excel` 可用，读取并遵循该技能。
2. 默认只读取和分析，不修改原工作簿。核对工作表、字段、范围、周期、单位、缺失值、重复值和异常值，明确统计口径与计算方法。
3. 将数据范围、统计口径、核心指标、主要发现、数据限制和可写入结论整理为写作依据，关键数字应能追溯到原始字段和计算过程。
4. 无法读取文件时，不得声称已分析；请用户粘贴相关数据或提供可读取的表格内容。

## 输出前复核

- 创建任务交付前按 `references/review-content.md` 和 `references/review-structure-format.md` 的检查项自查。
- 审查任务按 `references/review-workflow.md` 确定范围、判定、阻断性标记、输出格式和交叉提示，不把优化建议伪装成明确错误；输出格式参照 `references/review-output-examples.md`。
- DOCX 能打开或结构有效不代表公文合格；仍须检查文种、行文关系、要素、语言、格式和实际签发信息。
- 最终回复直接交付正文、审查结果或实际生成的文件，不展示内部分析底稿，除非用户要求。
