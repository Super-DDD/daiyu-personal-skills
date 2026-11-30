---
name: implement-spec
description: "按 ticket 依赖并行实现整份 spec，在同一条 integration branch 上集成代码、完成审查并按项目流程结项。"
---

<!-- 译自 https://github.com/mattpocock/skills/blob/abeeaf9/skills/engineering/implement-spec/SKILL.md -->

# Implement Spec · 统筹整份 spec 的实现

输入是一份 spec（功能规格说明）及其配套 ticket（开发工单），通常分别来自 `to-spec` 和 `to-tickets`。目标是在同一条 integration branch（集成分支）上实现整份 spec，并按项目的 issue tracker 流程逐项结单。如果尚不清楚项目使用哪个 issue tracker，请用户运行 [`$setup-matt-pocock-skills`](../setup-matt-pocock-skills/SKILL.md)。

根据工单之间的阻塞关系建立任务依赖图（task graph）。前置工单都已完成的工单构成当前可开工的集合（frontier）。每次合并后重新检查 frontier，尽可能让多名 implementer subagent 在后台并行工作。

每个 subagent 都从独立、全新的上下文窗口开始。派发任务时附上它能访问的 Skill 文件路径，例如 [tdd](../tdd/SKILL.md)。通过 context pointer 传递上下文，即直接引用 spec、ticket、调研笔记和既有提交，减少来回通信和重复转述。

## 执行步骤

1. 阅读 spec 和 ticket，梳理依赖，找出当前可开工的工单。
2. 如有必要，安排 exploration subagent 查阅相关代码或外部文档。确认它可以写文件，并让它将 Markdown 笔记保存在仓库外、后续 subagent 均可读取的目录，供实现时引用。
3. 创建集成分支。如果项目通过 PR 结单，或用户要求创建 PR，在第 5 步首次合并、集成分支有了领先主分支的提交后，创建草稿 PR。撰写正文时参照 [pr](../pr/SKILL.md)，注明合并后将关闭的 spec 和 ticket。
4. 为每张可开工的工单启动一个新的 implementer subagent，为其分配独立分支和 Git worktree。它负责三件事。

   - 开始前确认 worktree 所在的分支基于集成分支，基线有误时将其重置到集成分支。
   - 按 [tdd](../tdd/SKILL.md) 采用测试驱动开发（TDD）完成该工单。
   - 报告完成前，将集成分支的最新提交合入自己的分支。

5. 每当一个 implementer subagent 完成任务，安排 merger subagent 将其成果合入集成分支。
6. 检查合并是否解除了其他工单的阻塞，为新就绪的工单启动 implementer subagent。
7. 所有工单完成后，在集成分支上按 [code-review](../code-review/SKILL.md) 审查整体改动。将审查提出的全部问题交给同一个新启动的 implementer subagent 修复。
8. 如果已有草稿 PR，将其标记为可供审查。否则按项目的 issue tracker 流程逐项结单，并告知用户集成分支的名称。
9. 清理各 implementer subagent 使用的 worktree。
