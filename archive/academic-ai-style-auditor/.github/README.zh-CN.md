<p align="center"><img src="assets/cover.zh-CN.svg" alt="逐段检查学术文本中的模板化表达与作者声音弱化问题。" width="100%"></p>

<p align="center"><a href="README.md"><img src="assets/lang-en.svg" alt="Read in English" width="132" height="40"></a> <a href="README.zh-CN.md"><img src="assets/lang-zh.svg" alt="切换到简体中文" width="132" height="40"></a></p>

# Academic AI Style Auditor

**逐段检查学术文本中的模板化表达与作者声音弱化问题。**

[项目使用与维护入口](../README.md) · [报告问题](https://github.com/thejaytang/academic-ai-style-auditor/issues)

## 1. 能完成什么

- 将写作诊断与作者是否修改的决定分开。
- 先按需使用启发式预扫描，再结合逐段审查量表。


## 2. 从这里开始

将[技能目录](../academic-ai-style-auditor)安装到 Agent 的技能位置，然后提出请求：

```text
Use $academic-ai-style-auditor to review these paragraphs.
Preserve claims and citations. Explain the main style issue and offer a minimal revision.
```

## 3. 使用场景

以下为说明性场景；只有明确链接的运行产物才代表本次检查结果。

| 输入或请求 | 预期结果 |
|---|---|
| 泛泛的开头段落 | 针对具体性与段落功能的反馈 |
| 被抹平的作者声音 | 保守与较强两档修改建议 |

### 一个简短示例

以下为虚构文本示例，不是检测性能测试。

> In today's rapidly evolving landscape, this study aims to delve into the intricate relationship between explanation length and user trust.

**诊断：** 句子说明了研究关系，但通用背景铺垫和装饰性词语遮住了重点。

**最小修改：** “This study examines the relationship between explanation length and user trust.”

**成功标准：** 保留原有研究目的，不新增结果，也不判断作者是否使用了 AI。

```mermaid
flowchart TD
  N0["段落"]
  N1["可选启发式扫描"]
  N2["结合上下文审查"]
  N3["人工决定修改"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
```

## 4. 使用条件与当前边界

它不用于判定 AI 作者身份，也不证明文本由谁撰写。仅可选扫描脚本需要 Python。若需要文风匹配、论断与证据校准及修改后验证的完整编辑流程，可选 academic-humanizer。

## 5. 资料与来源

下面链接指向实现、操作说明或相关项目，便于进一步判断适用性。

- [项目指南](../README.md)
- [审查量表](../academic-ai-style-auditor/references/rubric.md)
- [更完整的编辑流程](https://github.com/thejaytang/academic-humanizer)

## 6. 许可与维护

许可与归属以根目录 [LICENSE](../LICENSE) 为准；第三方材料保留其原有条款。

本页为对外介绍。具体操作、约束和维护说明以链接的项目文档为准。展示页更新：2026-09-22。
