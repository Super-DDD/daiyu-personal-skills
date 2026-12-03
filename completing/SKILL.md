---
name: completing
description: "从 Building Confidence 定稿的 Spec 拆分工单、实现并集成，在集成版本上按原约定验收并交付证据。"
disable-model-invocation: true
---

# Completing

从用户在 [Building Confidence](../building-confidence/SKILL.md) 中认可的 Spec 出发，在目标代码仓库实现其中的功能。用同一份 Spec 指导拆单和验收。集成版本满足验收约定、证据可供用户复核后，按项目约定结项。

## 1. 从 Spec 拆分工单

读取 Home Repo 中的 Spec 全文，确认目标代码仓库。已有工单覆盖当前 Spec 且拆分方案已经用户确认时，直接复用。需要拆单时，调用一次 [$to-tickets](../matt-pocock/to-tickets/SKILL.md)，传入 Spec 路径、目标仓库和工单存放方式。沿用目标项目的工单约定，个人任务默认将 Markdown 工单保存在目标仓库的 `.scratch/<任务>/issues/`。每张工单引用原 Spec，写清可独立验证的行为和前置依赖。

拆分方案经用户确认、工单保存后，由 `$to-tickets` 向主 Agent 交回工单清单。每张工单列出自己的位置和前置依赖。本地工单给出从独立 worktree 也能打开的文件绝对路径，线上工单给出 issue 链接。复用已有工单时，由主 Agent 按同样格式整理清单。

## 2. 按依赖实现并集成

主 Agent 将原 Spec 路径、工单清单和目标仓库交给 [$implement-spec](../matt-pocock/implement-spec/SKILL.md)，约定本次调用到交回待验收提交为止。按工单依赖安排实现，由 subagent 在独立 worktree 中按 TDD 开发，将成果合入同一条集成分支。完成整体代码审查并修复发现的问题后，交回集成分支和待验收的提交。

## 3. 在集成版本上验收并交付

调用 [$verifying](../verifying/SKILL.md)，交给它原 Spec、比较基线、待验收的集成提交、运行入口和已有代码审查报告。由它在该版本上执行原 Spec 的端到端验收，保存证据并交回逐项核验报告。

主 Agent 根据 `$verifying` 的报告逐项核对原 Spec。若有「未通过」项，修复后将新的集成提交和受影响的场景交给 `$verifying` 复验并更新证据。若有「未验证」项，保持待验收状态，说明缺口，补齐条件后交给 `$verifying` 补验。

每项约定都有适用于待交付提交的通过证据后，主 Agent 才按项目约定将草稿 PR 标记为可审查或关闭工单，清理本次实现使用的 worktree，并向用户提供集成分支、已验收的提交、核验结论和证据位置。
