<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark.svg">
    <img src="assets/brand/logo-light.svg" width="390" alt="政务公文审查">
  </picture>
  <br>
  <a href="https://github.com/Hare-Success/government-official-document">
    <img src="https://img.shields.io/github/stars/Hare-Success/government-official-document?label=%E6%94%B6%E8%97%8F%E6%98%9F%E6%A0%87&color=1B3149" alt="GitHub 星标">
  </a>
  <a href="https://github.com/Hare-Success/government-official-document/commits/master">
    <img src="https://img.shields.io/github/last-commit/Hare-Success/government-official-document?label=%E6%9C%80%E8%BF%91%E6%9B%B4%E6%96%B0&color=B92B31" alt="最近更新">
  </a>
  <a href="#版本与许可">
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="版本：1.0.0">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-orange" alt="许可证：PolyForm Noncommercial 1.0.0（非商业用途）">
  </a>
</p>

# 政务公文 Skill

面向中文党政机关公文审查、行文规则校验与文种判断的开放 Skill 项目。支持 15 类法定文种，提供内容审查、结构与格式审查及 Excel／CSV 数据辅助核对能力。

当前阶段只保留审查能力，不修改原文，不生成修改稿，也不做批注、修订。公文起草、修改、批注、修订、模板管理和内置 DOCX 模板已暂时移出项目，待审查规则稳定后再恢复。

## 主要功能

- **内容审查**：检查错别字、语言、用词、内容逻辑、文种与行文、事实一致性、标点符号和数字用法；点名单项时只查该项。
- **结构与格式审查**：检查标题、结构层次、公文要素、附件、署名日期，以及实际可读取的 Word 页面、字体、段落、页码和版记。
- **统一审查输出**：按固定结构输出审查范围、问题表、阻断性标记和汇总，区分明确错误、优化建议、待用户确认，样例见 `references/review-output-examples.md`。
- **数据辅助核对**：读取 Excel／CSV，形成可追溯的核对依据，不虚构数据或结论。
- **审查意图归一**：把用户的口语说法、单项或复合诉求归到既有检查项，区分单查、排除、追加、全面审查和需要确认的歧义，见 `references/intent-routing.md`。
- **用词与语言表达参考**：只有范围含“用词”或“语言”并发现具体候选问题时，按需读取 `references/usage/` 下的短参考卡，作优化建议和防误判；不得据此判明确错误，也不改变文种选择、逻辑或结构判断。

## 支持的文种

决议、决定、命令（令）、公报、公告、通告、意见、通知、通报、报告、请示、批复、议案、函、纪要。

## 项目结构

```text
government-official-document/
├── SKILL.md                              # Skill 入口、触发描述和任务路由
├── references/
│   ├── common-standard.md                # 通用公文要求
│   ├── document-types.md                 # 15 类文种索引
│   ├── intent-routing.md                 # 审查意图识别、检查项词例与范围限定
│   ├── review-workflow.md                # 审查范围、判定、阻断性标记、输出和交叉提示
│   ├── review-content.md                 # 内容类检查清单
│   ├── review-structure-format.md        # 结构、要素与版式检查清单
│   ├── review-output-examples.md         # 审查输出格式示例
│   ├── conduct-rules.md                  # 行文、协商和签发规则
│   ├── format-standard.md                # 公文版式规则
│   ├── punctuation-standard.md           # 标点符号检查规则
│   ├── numeral-standard.md               # 数字用法检查规则
│   ├── types/                            # 各文种专属规则
│   └── usage/                            # 按需加载的用词、语言表达参考卡（非规范）
└── LICENSE                               # PolyForm Noncommercial License 1.0.0 非商业许可全文
```

## 安装与使用

这个项目是一组规则文档，不是要启动的程序。可以**下载后直接交给 AI 阅读**，也可以**安装为平台的 Skill**。前者适合试用或临时使用，后者适合在同一个平台反复使用。

### 方式一：下载后直接交给 AI（无需安装）

1. 在 [GitHub 项目页](https://github.com/Hare-Success/government-official-document) 选择 **Code → Download ZIP**，或执行 `git clone https://github.com/Hare-Success/government-official-document.git`，解压到 AI 能读取的位置。
2. 把要审查的公文和这个项目文件夹一起交给 AI。如果使用的产品不支持选择文件夹，就上传 `SKILL.md` 及 `references/` 中的文件；只提供入口文件而不提供被引用的规则文件，会影响需要这些规则的检查。
3. 明确告诉 AI 按这套规则工作，例如：

   ```text
   先阅读这个文件夹里的 SKILL.md，按其中规则和它引用的文件审查我附上的通知。只查错别字和标点，其他不查。
   ```

直接交给 AI 时，项目只是本轮对话里的参考资料，并未登记到平台的技能列表。只有当所用产品能让模型访问这些文件，并且你明确要求它阅读、按规则执行时，它才会按项目规则审查。**每次新会话通常都要重新提供项目或路径**，也不能依靠 `description` 被平台自动召回。建议提供完整文件夹，而不是只粘贴 `SKILL.md` 的正文。

### 方式二：安装为平台 Skill

把项目放到平台会扫描的 Skills 目录，使目录内的 `SKILL.md` 可以直接找到。仍建议保持项目目录名为 `government-official-document`，与入口中的 `name` 一致：

```text
government-official-document/
├── SKILL.md
├── references/
└── README.md
```

以 **DeepSeek Harness（DSH）** 为例，可以装在用户级，也可以只对某个项目生效：

| 生效范围 | 可用的目录（任选其一） |
| --- | --- |
| 用户级：该用户的其他项目也可发现 | `~/.agents/skills/government-official-document/` 或 `~/.dsh/skills/government-official-document/` |
| 项目级：仅在该项目根目录工作时发现 | `<项目根目录>/.agents/skills/government-official-document/` 或 `<项目根目录>/.dsh/skills/government-official-document/` |

Windows 中 `~` 对应用户目录（如 `%USERPROFILE%`）。例如在 PowerShell 中直接克隆：

```powershell
git clone https://github.com/Hare-Success/government-official-document.git "$HOME\.agents\skills\government-official-document"
```

也可以用 Download ZIP，解压后把包含 `SKILL.md` 的那一层文件夹放到上述目录。注意不要多套一层文件夹，否则平台可能找不到入口文件。安装后新开一个会话，直接用自然语言提出审查要求即可；同一会话中如果技能列表没有更新，可重新加载或新开会话。**其他 AI 平台**的 Skills 目录不同，按其官方说明放入对应目录即可，不要把 DSH 的路径直接当成所有平台的通用路径。

### 方式三：让能操作文件的 AI 协助安装

把 GitHub 地址或解压后的项目路径交给一个能写文件、执行命令的 AI，例如：

```text
请把 https://github.com/Hare-Success/government-official-document 安装为当前 AI 使用的 Skill。
先确认当前平台的技能目录和发现规则，再把完整项目放到正确位置，确认入口文件能够被发现；
安装后告诉我如何在新会话中调用。不要只把规则内容保存在本次对话里。
```

这种方式最终仍是方式二的安装，只是由 AI 去定位目录和复制文件。它要求 AI 有相应的文件系统权限，并能查证所在平台的安装规则；只有网页聊天能力、不能写入本地或远端技能目录的 AI，无法完成“安装”，最多只能在当前会话按方式一读取项目。

### 怎么选

| 方式 | 适合场景 | 新会话是否还要重新提供项目 | 是否登记为平台可发现的技能 |
| --- | --- | --- | --- |
| 下载后直接交给 AI | 试用、偶尔使用或换用不同 AI | 通常需要 | 否；在本轮明确要求它按 `SKILL.md` 工作 |
| 手动安装到 Skills 目录 | 在固定平台长期使用 | 不需要，只要该技能仍在已安装列表中 | 是；是否被调用仍由模型结合描述和用户请求判断 |
| 让 AI 协助安装 | 不熟悉平台目录，但所用 AI 能读写文件 | 不需要 | 取决于最终是否安装到正确位置 |

回归用例用于验证路由，不属于公文审查的必需文件。放在普通工作目录里不等于正式安装；只有放到平台会发现的技能目录，才可能在后续会话中按 `SKILL.md` 的触发描述自动调用。

## 使用示例

```text
看下这份公文的内容对不对，有没有语病或前后矛盾。
只检查这篇公文的标点符号。
检查结构、公文要素是否完整。
检查 Word 排版是否符合公文格式要求。
全面审查这份公文的内容、结构和格式。
只检查错别字、语病和标点。
这份材料适合用什么文种？
```

宽泛的内容审查默认执行完整内容类检查，点名单项时只查该项。单独完成一类审查后可提示是否继续另一类，但不自动扩展；用户明确限定只查某项或已经完成第二类检查时，不循环提示。用户列出多个检查项时，逐项全部检查；审查范围不明确或“检查内容格式”等表述存在歧义时，先确认再执行。

审查前先按 `references/intent-routing.md` 归一用户的实际诉求；词例和范围限定以该文件为准，审查规则和输出格式不变。

起草公文、修改文稿、批注、修订、按模板写作或套用内置模板的请求，当前阶段不由本 Skill 承担。

## 公文用词与语言表达参考

项目只保留两张**独立的审查速查卡**，不随项目保存提炼正文库、原始网页、采集件或中间数据集。两张卡是此前从公开公文语料中筛选、整理的写法参照，不是规范、完整词表或可查询的证据库。原语料与逐篇底库已清理；卡内不保留来源篇号、内部编号、命中篇数或机关数，只看写法、简要用法提示和替换示例。

1. 用户范围含“用词”，且对语体、称谓、文种用语或搭配有具体疑点时，按需读 [用词参考卡](references/usage/lexical-reference.md)（28 个词语或搭配，分 5 组）；范围含“语言”，且需要复核句内表达时，按需读 [语言表达与句式参考卡](references/usage/syntax-reference.md)（27 条句内句式，分 7 组）。其他检查不读取。
2. 两张卡只有**优化建议或防误判**作用，不得作为明确错误的依据；卡内已有写法不豁免客观语病或条款要求，卡内未见也不等于错误。写法冲突时结合当前语境和适用规则判断，不硬套。用词与语言类参考卡型建议合计每轮最多 3 条。
3. 如附参考卡，只能写在具体优化理由之后：`语料参考：公文用词参考卡（仅作已见写法参照，非规范依据）`，或句式参考卡同格式；不得写成规范依据，也不新增输出列。
4. 标题、段序、论证链、文种选择、内容逻辑、事实一致性、结构、版式、标点与数字不接入参考卡。八列输出、三类判定、阻断清单和既有检查范围不变。

接入入口见 [SKILL.md](SKILL.md) 加载规则、[review-content.md](references/review-content.md) 的“语言表达”“用词规范”和 [review-workflow.md](references/review-workflow.md) 第三节第二项“语料参考边界”；[intent-routing.md](references/intent-routing.md) 未改。

## 审查流程

审查只有两个一级分类：**内容审查**和**结构与格式审查**。“文种行文”是内容审查的 8 个检查项之一，负责判断文种是否适当、行文关系是否正确；用户只问“适合用什么文种”“文种对不对”“行文关系是否恰当”时，按单项处理，只执行这一项，并在问题表前先给出文种及行文关系判断结论和理由。

![政务公文审查全流程：先定范围，按范围取规则，分项审查，再判定与交付](assets/review-workflow.png)

阻断清单固定为：文种选择错误；违反行文规则；缺少合法有效所必需的要素；核心事实矛盾；涉密信息。待用户确认事项一律不标阻断，清单之外的明确错误也不标阻断。

## 平台能力衔接

本 Skill 只负责公文审查规则和流程，Word/Excel 文件的读取和读取结果验证由当前平台实际提供的文档或表格技能完成，不为本 Skill 另建同类技能；不调用这些技能修改、批注或修订文件。当前环境实际可用哪个就用哪个，候选技能包括 Kimi 环境的 `kimi-word:kimi-word`、`kimi-excel:kimi-excel`，DSH 环境的 `office`，以及其他等效 Word/文档或表格技能；具体优先级、降级和格式边界见 `SKILL.md` 的“Word 与 Excel 能力衔接”。

## 规则依据

项目依据《党政机关公文处理工作条例》以及以下标准整理检查规则：

- GB/T 9704—2012《党政机关公文格式》
- GB/T 15834—2011《标点符号用法》
- GB/T 15835—2011《出版物上数字用法》

## 使用边界

- 以用户原文、附件和可靠材料为事实依据，不虚构单位、人名、数据、时间、政策依据、会议结论或签发信息。
- 文本逻辑自洽不等于事实真实，没有材料支持的事实只能列为待核实。
- 不判断事项是否可行、能否落地或是否具备实施条件，由用户结合实际资源和执行条件确定。
- 未提供附件时，不对正文与附件内容一致作确定结论。
- 未实际渲染页面时，不声称已经完成视觉版式验收。
- AI 审查不代替发文机关办公室审核、负责人签发、协商会签、定密和印制程序。

## 版本与许可

- 当前版本：**v1.0.0**。顶部版本徽章为静态标注（暂未对应 Git tag）；后续调整版本号时请同步修改 README 顶部徽章中的版本数字。
- 本项目的规则文档、流程与代码依据 **[PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0)**（非商业许可）授权，正式英文协议全文见 [LICENSE](LICENSE)。
- **非商业使用（协议允许）**：在非商业目的下使用、复制、修改和再分发本项目。按协议原文，个人研究、实验、测试、个人学习、业余项目等不预期商业应用的用途，以及慈善组织、教育机构、公共研究机构、公共安全和健康组织、环保组织、**政府机关**的使用（**不因经费来源或资金附带义务而影响**），属于协议允许用途。
- **商业使用（须另行授权）**：以商业目的使用本项目不在本许可授权范围内；如需用于商业项目、商业服务或经营性用途，请事先联系项目版权人（GitHub：`Hare-Success`）另行取得授权。
- **再分发义务**：向他人提供本项目全部或部分内容时，必须同时提供协议全文或上述协议 URL，以及 `LICENSE` 末尾的 `Required Notice:` 版权行；不得再许可或转让本许可（协议 No Other Rights 条款）。
- 以上中文说明仅为方便理解的摘要，正式权利义务以 `LICENSE` 英文原文为准。本许可仅覆盖本项目作者的原创内容，不包含《党政机关公文处理工作条例》条文、GB/T 国家标准原文及用户自行上传材料的版权或其他权利。

## 开放共建

欢迎通过 Issues 反馈公文场景、意图识别、规则冲突和审查输出问题，也欢迎通过 Pull Requests 提交改进。提交内容请勿包含未公开公文、个人敏感信息、内部会议材料或真实签发信息。提交 Pull Request 即表示您确认有权提交该内容，并同意其按本项目的 PolyForm Noncommercial License 1.0.0 条款授权。
