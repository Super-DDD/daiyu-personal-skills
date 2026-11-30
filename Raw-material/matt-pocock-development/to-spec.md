---
name: to-spec
description: "把已有讨论整理成 spec，与用户确认用于测试的 seam 后发布到项目的 issue tracker。"
disable-model-invocation: true
---

<!-- 译自 https://github.com/mattpocock/skills/blob/abeeaf9/skills/engineering/to-spec/SKILL.md -->

# To Spec · 编写功能规格说明

结合当前对话和代码库现状，将已经明确的需求、实现决策和测试决策写成一份 spec（功能规格说明）。直接整理已有讨论，无需重新访谈。

沿用项目配置的 issue tracker 和 triage 标签。如果配置信息不全，请用户运行 [`/setup-matt-pocock-skills`](setup-matt-pocock-skills.md)。

## 步骤

1. 如果尚不熟悉相关代码，先查明现有实现。spec 全文采用项目术语表中的领域用语，并遵循适用于这部分代码的架构决策记录（ADR）。
2. 说明准备在哪些 **seam** 上验证功能。这里的 seam 是无需改动该处代码就能替换行为的位置。优先利用现有 seam，选择能验证目标行为的最高层级。确需新增时，也放在尽可能高的层级。尽量减少分散在代码库各处的 seam，理想情况下只需一处。请用户确认所选位置符合预期。
3. 按下列模板撰写 spec，发布到项目的 issue tracker 并添加 `ready-for-agent` 标签，供 agent 直接领取。

<spec-template>

## Problem Statement

从用户视角描述他们遇到的问题。

## Solution

从用户视角说明采用该方案后，他们可以怎样解决问题。

## User Stories

逐条编号，充分覆盖这项功能涉及的角色、使用情境和预期收益。每条都采用「作为〈角色〉，我希望〈能做什么〉，以便〈获得什么收益〉」的形式。

<user-story-example>

1. 作为手机银行客户，我希望能查看各账户的余额，以便安排支出。

</user-story-example>

## Implementation Decisions

列出已经确定的事项，包括拟新增或修改的模块、需要调整的模块接口、开发者澄清的技术问题，以及架构取舍、schema 变更、API 契约或具体交互。

具体文件路径和代码容易过时，通常略去。如果原型中的状态机、reducer、schema 或类型结构比文字更能准确表达某项决定，就在该项下摘录体现决策的最小片段，并注明原型来源。

## Testing Decisions

写明测试应验证哪些可观察的外部行为，使断言独立于实现细节。列出需要测试的模块，以及代码库中可供参照的同类测试。

## Out of Scope

明确本次规格未涵盖的事项。

## Further Notes

记录与该功能有关的其他信息。

</spec-template>
