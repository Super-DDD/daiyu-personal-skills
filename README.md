# Personal Skills

个人维护的手动 Skill 集合。

## 工作流程入口

| 入口 | 采用的工作方式 | 调用示例 |
| --- | --- | --- |
| [`$learn-or-do`](learn-or-do/SKILL.md) | 按当前任务选择 Skill，说明选择并直接执行学习、实践、实现或验证等环节。 | `$learn-or-do 导出功能的方案已定，我想按方案实现。` |
| [`$ask-matt`](ask-matt/SKILL.md) | 按 Matt Pocock 的标准开发流程选步，可从想法、spec、ticket 或代码改动开始。 | `$ask-matt 导出功能的 spec 已写好，我想拆成 ticket。` |

## 其他 Skill 与参考资料

- [`$aligning`](aligning/SKILL.md) 围绕一个问题持续追问，通过逐轮访谈对齐双方的目标、想法或需求。
- [`$challenging`](challenging/SKILL.md) 围绕刚讨论过的关键点逐轮出判断题，每轮答后给反馈，再根据你的回答继续追问。
- [`$building-confidence`](building-confidence/SKILL.md) 在实现前把已对齐的需求和验收约定写成一份 Spec，供交付时核验。
- [`$completing`](completing/SKILL.md) 从已确认的 Spec 拆分工单、集成实现，按原验收约定交付证据。
- [`$reviewing`](reviewing/SKILL.md) 按行为或用例通读同一版本的代码，处理评论并复看修订。例：`$reviewing 陪我审这次导出功能的改动。`
- [`$flexrec-ps-capacity`](flexrec-ps-capacity/SKILL.md) 根据训练任务加载的 ckpt 生成推荐 PS 台数、分表权重及告警配置示例。
- [`$verifying`](verifying/SKILL.md) 核对当前成果与约定，给出证据。[`$show-me`](show-me/SKILL.md) 展示本轮实际变化，可在任一阶段单独调用。
- [`$human-pr`](human-pr/SKILL.md) 在 GitLab 上逐份审查 MR，根据评论更新原 MR。通读源码时用 [`$walking-through-code`](walking-through-code/SKILL.md)，检验理解时参考 [`$challenging`](challenging/SKILL.md)。
- 需要专门分析业务问题、需求或概要设计时，见[软件工程理解与概要设计](learn-or-do/references/software-engineering.md)。
- [Thought to Skill](thought-to-skill/SKILL.md) 将经验、想法与实践反馈提炼为可试用的 Skill。
- [Skill Review](skill-review/SKILL.md) 审查指定的 Skill，给出修改建议，待用户认可后落实。
- [Case to Code](case-to-code/SKILL.md) 从一个用例逐层推演一套设计，复核后请用户确认。例：`$case-to-code 和我一起设计训练指标的周期上报。`
- [Evaluating Options](evaluating-options/SKILL.md) 沿同一用例比较两套设计并给出取舍建议。例：`$evaluating-options 帮我比较这两套指标上报方案。`
- [Bro｜说人话](bro/SKILL.md) 是 [Poteto 的 bro](https://github.com/cursor/plugins/blob/7a58391/pstack/skills/bro/SKILL.md) 的中文译本。
- [Why｜追溯决策理由](why/SKILL.md) 是 [Poteto 的 why](https://github.com/cursor/plugins/blob/7a58391/pstack/skills/why/SKILL.md) 的中文译本。
- [Handoff｜交接](handoff/SKILL.md) 是 [Matt Pocock 的 handoff](https://github.com/mattpocock/skills/blob/abeeaf9/skills/productivity/handoff/SKILL.md) 的中文译本。
- [Writing for Agents｜为 Agent 编写文档](writing-for-agents/SKILL.md) 是 [Matt Pocock 的 writing-for-agents](https://github.com/mattpocock/skills/blob/abeeaf9/skills/productivity/writing-for-agents/SKILL.md) 的中文译本，按个人偏好设为手动调用。
- [Teach · 引导式教学](teach/SKILL.md) 是 Matt Pocock 的跨会话教学 Skill 中文译本，包含学习目标、学习记录、资源清单和术语表模板。
- [Matt Pocock 开发流程中文译稿](Raw-material/matt-pocock-development/README.md) 收录从想法到交付的主流程、相关 Skill 和术语索引约定。
- `Raw-material/` 保存原始设想、早期版本和摘出的材料。

## 本机使用

本仓库位于 Obsidian 笔记库根目录的 `daiyu-personal-skills/`，完整保存文件和 Git 历史。Codex 的 `~/.codex/skills/` 中为各 Skill 建有同名软链接，分别指向本仓库的同名目录。`~/daiyu-personal-skills` 是指向本仓库的兼容链接。

更新后在本仓库提交并推送：

```sh
git add ask-matt grill-me grilling grill-with-docs domain-modeling prototype setup-matt-pocock-skills to-spec to-tickets implement-spec teach tdd codebase-design code-review human-pr walking-through-code reviewing challenging pr retro intent spec modeling implement completing bro why challenge-me handoff writing-for-agents learn-or-do verifying show-me thought-to-skill problem-definition requirements-analysis high-level-design Raw-material README.md
git commit -m "Update personal skills"
git push
```

其他设备先将本仓库克隆到 Obsidian 笔记库根目录的 `daiyu-personal-skills/`，再将所需 Skill 目录链接或安装到该设备的 Skill 目录。笔记库位置改变时需调整外部链接。更新使用 `git pull --ff-only`。

## 第三方许可

以下目录中的上游内容及其译稿采用 MIT License。

- Copyright (c) 2026 Lauren Tan — `bro/`、`why/`。
- Copyright (c) 2026 Matt Pocock — `Raw-material/matt-pocock-development/`、`ask-matt/`、`code-review/`、`codebase-design/`、`domain-modeling/`、`grill-me/`、`grill-with-docs/`、`grilling/`、`handoff/`、`implement-spec/`、`pr/`、`prototype/`、`retro/`、`setup-matt-pocock-skills/`、`teach/`、`tdd/`、`to-spec/`、`to-tickets/`、`writing-for-agents/`。

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
