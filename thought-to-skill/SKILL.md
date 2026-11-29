---
name: thought-to-skill
disable-model-invocation: true
description: "把想复用的经验或做法整理成大纲，经用户认可后写成 Skill 初版，再交给 Skill Review 打磨用语。"
---

# Thought to Skill

目标是得到一份用户认可的 Skill 初版。动笔前，向用户展示本轮的大纲或拟议改动。用户同意后，按约定范围完成涉及的文件修改。需要扩大范围时，再征求用户意见。

## 1. 用 Aligning 确认大纲

用 [$aligning](../aligning/SKILL.md) 围绕用户想复用的做法逐轮讨论。直接用 Aligning 收尾时的[四项总结](../aligning/inspect-structure.md)作为初版大纲。在大纲中写明目标 Skill 的触发方式：由用户手动调用，还是也允许 Agent 根据任务选择。

在 Modeling 中为目标 Skill 的整体流程选定以下一种结构，说明流程从哪里开始、何时结束。

- **线性结构（linear sequence）**　从第一步按顺序执行到最后一步，完成最后一步即结束。
- **树形结构（decision tree）**　如果后续要讨论什么取决于用户的回答，按[树形工作流程](references/decision-tree.md)设计。

将这份大纲呈给用户，确认是否可以据此成稿。有出入就围绕差异修订，用户同意后再写初版。

## 2. 将共识写成 Skill 初版

按大纲中已确认的触发方式和整体结构，参照 [Writing for Agents](../writing-for-agents/SKILL.md)，把共识写成日后调用这个 Skill 时能直接执行的指令。

- **Background 和 Intent → 描述。** 从背景与意图中提炼使用场景和用途，写入 `description`。
- **正文开头。** 结合流程起点和 Spec，先说明从用户的什么问题、材料或情境出发，要达成什么结果。再写明执行时需要遵守的约束，以及怎样判断任务已经完成。
- **Modeling → 正文步骤。** 用动态过程安排动作和顺序，把关键概念、职责和关系放在影响执行判断的位置。

写完后交给用户查看。若要调整，先说明准备改哪里、改后会怎样工作，获同意后修改，再交用户核对。用户明确认可初版后，才进入用语打磨。

## 3. 交给 Skill Review 打磨用语

主 Agent 启动审阅 sub-agent，把已认可的大纲和初版交给它。sub-agent 按 [$skill-review](../skill-review/SKILL.md) 审读，将需要调整的原句、建议改法和理由交回主 Agent，完成审阅。

主 Agent 与用户核对建议，落实用户采纳的修改，再展示结果。用户仍有意见，就围绕差异继续调整。用户认可当前版本，本次工作结束。
