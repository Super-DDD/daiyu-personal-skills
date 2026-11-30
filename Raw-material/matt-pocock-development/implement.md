---
name: implement
description: "按 spec 或 ticket 完成指定的开发任务。"
disable-model-invocation: true
---

# Implement · 实现单项开发任务

按用户给出的 spec 或 ticket 完成指定的开发任务。如果用户提供的是 ticket 引用，先到项目的 issue tracker 读取对应工单，并在动手前说出标题。引用指向不明确时，请用户澄清。

尽可能在事先约定的 seam 上，调用 [tdd](tdd.md) 采用测试驱动开发（TDD）实现目标行为。开发过程中经常运行类型检查，并单独运行相关测试文件。实现完成后，运行一次完整测试套件。

完成后，调用 [code-review](code-review.md) 审查改动，然后将成果提交到当前分支。

[英文原文](https://github.com/mattpocock/skills/blob/abeeaf9/skills/engineering/implement/SKILL.md)
