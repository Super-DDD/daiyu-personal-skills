# Personal Skills

个人维护的 Skill 集合。自编 Skill 位于仓库根目录，Matt Pocock 的译本和改编版集中在 [matt-pocock/](matt-pocock/)。

## 工作流程入口

| 入口 | 采用的工作方式 | 调用示例 |
| --- | --- | --- |
| [`$learn-or-do`](learn-or-do/SKILL.md) | 按当前任务选择 Skill，说明选择并直接执行学习、实践、实现或验证等环节。 | `$learn-or-do 导出功能的方案已定，我想按方案实现。` |
| [`$ask-matt`](matt-pocock/ask-matt/SKILL.md) | 按 Matt Pocock 的标准开发流程选步，可从想法、spec、ticket 或代码改动开始。 | `$ask-matt 导出功能的 spec 已写好，我想拆成 ticket。` |

## 个人 Skills 与参考资料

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

[Raw-material/](Raw-material/) 保存原始设想、早期版本和摘出的材料。

## Poteto 的 Skills

- [Bro｜说人话](bro/SKILL.md) 是 [Poteto 的 bro](https://github.com/cursor/plugins/blob/7a58391/pstack/skills/bro/SKILL.md) 的中文译本。
- [Why｜追溯决策理由](why/SKILL.md) 是 [Poteto 的 why](https://github.com/cursor/plugins/blob/7a58391/pstack/skills/why/SKILL.md) 的中文译本。

## Matt Pocock 的 Skills

开发流程从 [`$ask-matt`](matt-pocock/ask-matt/SKILL.md) 进入，[完整目录](matt-pocock/)包含各环节的独立 Skill。

- [Handoff｜交接](matt-pocock/handoff/SKILL.md) 是 [Matt Pocock 的 handoff](https://github.com/mattpocock/skills/blob/abeeaf9/skills/productivity/handoff/SKILL.md) 的中文译本。
- [Writing for Agents｜为 Agent 编写文档](matt-pocock/writing-for-agents/SKILL.md) 是 [Matt Pocock 的 writing-for-agents](https://github.com/mattpocock/skills/blob/abeeaf9/skills/productivity/writing-for-agents/SKILL.md) 的中文译本，按个人偏好设为手动调用。
- [Teach · 引导式教学](matt-pocock/teach/SKILL.md) 是 Matt Pocock 的跨会话教学 Skill 中文译本，包含学习目标、学习记录、资源清单和术语表模板。
- [Matt Pocock 开发流程中文译稿](Raw-material/matt-pocock-development/README.md) 收录从想法到交付的主流程、相关 Skill 和术语索引约定。

## 本机使用

在 Obsidian 笔记库中使用时，将仓库克隆到笔记库根目录的 `daiyu-personal-skills/`。本机也可通过指向该仓库的兼容链接 `~/daiyu-personal-skills` 访问。其他设备用 `git pull --ff-only` 更新。

通过 `~/.codex/skills/` 安装时，每个软链接使用 Skill 原名，指向实际含有 `SKILL.md` 的目录。已有安装在更新后，可从本仓库根目录运行以下命令，把指向旧位置的 Matt Skill 软链接迁到新目录。

```sh
for skill in "$PWD"/matt-pocock/*; do
  name=${skill##*/}
  link="$HOME/.codex/skills/$name"
  if [ -L "$link" ] && [ ! -e "$link" ]; then
    case "$(readlink "$link")" in
      "$PWD/$name"|"$HOME/daiyu-personal-skills/$name") ln -sfn "$skill" "$link" ;;
    esac
  fi
done
```

新装时可按需链接单个 Skill。例如，在仓库根目录运行 `ln -s "$PWD/matt-pocock/teach" "$HOME/.codex/skills/teach"` 后即可通过 `$teach` 调用。

更新 Skill 后，在本仓库内用 `git add -- <本次修改的路径>` 暂存相关文件，再运行 `git commit` 和 `git push`。

## 第三方许可

以下目录中的上游内容及其译稿采用 MIT License。

- Copyright (c) 2026 Lauren Tan — `bro/`、`why/`。
- Copyright (c) 2026 Matt Pocock — `matt-pocock/`、`Raw-material/matt-pocock-development/`。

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
