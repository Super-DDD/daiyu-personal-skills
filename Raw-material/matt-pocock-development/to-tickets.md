---
name: to-tickets
description: "将计划、spec 或已有讨论拆成可独立验证的 ticket，确认前置依赖后，按项目约定发布。"
disable-model-invocation: true
---

<!-- 译自 https://github.com/mattpocock/skills/blob/abeeaf9/skills/engineering/to-tickets/SKILL.md -->

# To Tickets · 拆分开发工单

把一项工作拆成一组 ticket（开发工单）。每张工单打通一条可演示或验证的端到端路径，并明确哪些前置工单完成后才能开工。

沿用项目配置的 issue tracker 和 triage 标签。如果配置不明，请用户运行 [`/setup-matt-pocock-skills`](setup-matt-pocock-skills.md)。

## 1. 收集已有信息

从当前对话出发。如果用户提供了 spec 路径、issue 编号或链接，阅读其完整正文及所有评论。

## 2. 了解相关代码

尚未查看代码库时，先弄清现有实现。工单标题和描述采用项目术语表中的领域用语，并遵循相关架构决策记录（ADR）。留意哪些预备性重构（prefactoring）能降低后续实现的难度。

## 3. 沿端到端路径拆分

采用纵向切片（vertical slice）。原文所说的 *tracer bullet*，是指先让一条范围很窄的路径贯穿所涉及的各层，并能实际运行。

<vertical-slice-rules>

- 每张工单交付一项完整行为，贯通所需的 schema、API、界面和测试。
- 每个切片完成后都可以单独演示或验证。
- 每张工单的规模应允许 agent 在一个新的上下文窗口内完成。
- 如需预备性重构，将其排在相应功能改动之前。

</vertical-slice-rules>

为每张 ticket 列出它的 blocker，即开工前必须完成的前置工单。依赖图中的每条阻塞关系就是一条 blocking edge。没有 blocker 的工单可以立即开始。

**波及整个代码库的机械性重构**可能无法按功能切片。例如，重命名一列或更改共享符号的类型，可能同时影响数千处调用，使任何一个功能切片都无法独立通过检查。此时采用「扩展—迁移—收缩」的顺序（expand–contract）。

1. 扩展。保留旧形式，同时引入新形式，使现有调用继续工作。
2. 迁移。按影响范围分批迁移调用点，例如每个包或目录一批。每批单独建单，依赖扩展工单。借助新旧形式共存，让CI 检查逐批保持通过。
3. 收缩。所有调用点迁移完毕后删除旧形式。收缩工单依赖全部迁移工单。

如果各批次仍无法独立通过检查，保留上述顺序，让各批次共用一条 integration branch（集成分支）。最后建一张「集成并验证」工单，依赖所有批次，由这张工单统一确保检查通过。

## 4. 与用户确认拆分方案

按编号列出每张工单的**标题**、**前置工单**和**交付的端到端行为**。请用户判断每张工单是否过大或过小、列出的依赖是否确实会阻止开工，以及哪些工单应合并或继续拆分。根据反馈调整，直到用户认可。

## 5. 发布工单

按项目配置的方式发布已确认的工单，先创建前置工单，再创建依赖它的工单。

- **本地文件。** 每张工单单独写入 `.scratch/<feature-slug>/issues/<NN>-<slug>.md`。从 `01` 开始按依赖顺序编号，在 `Blocked by` 字段列出前置工单的编号或标题。
- **Issue tracker（如 GitHub、Linear）。** 为每张 ticket 创建一个 issue。优先用平台原生的阻塞关系记录依赖，否则在 `Blocked by` 字段引用前置 issue 的实际编号。如果工作来自已有 issue，按项目的 tracker 文档将各工单建为它的 sub-issue。除非另有指示，添加 `ready-for-agent` 标签，供 agent 领取。

优先处理当前的 frontier，即所有前置依赖都已满足、可以开工的那组 ticket。若依赖关系构成单链，就沿链依次推进。保留父 issue 的内容和状态。

<local-ticket-template>

# <NN>：<工单标题>

**What to build:** 从用户视角描述这张工单交付的端到端行为。

**Blocked by:** 列出前置工单的编号或标题。可以立即开工时填 `None (can start immediately)`。

**Status:** ready-for-agent

- [ ] 验收条件 1
- [ ] 验收条件 2

</local-ticket-template>

<issue-template>

## Parent

引用父 issue。仅在来源为已有 issue 时保留本节。

## What to build

从用户视角描述这张工单交付的端到端行为。

## Acceptance criteria

- [ ] 验收条件 1
- [ ] 验收条件 2

## Blocked by

逐一引用前置工单。可以立即开工时填 `None (can start immediately)`。已使用平台原生阻塞关系时省略本节。

</issue-template>

两种模板都应省略容易过时的具体文件路径和代码。若原型中的状态机、reducer、schema 或类型结构比文字更能准确表达某项决策，可就地摘录承载该决策的片段，并注明原型来源。
