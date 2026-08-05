# my-family-tradition-report-skill

📋 Codex Skill — 用于完成高校《我的家风家训》社会调查报告

## 简介

这是一个 [Codex](https://codex.openai.com/) Skill，专门帮助学生完成高校《我的家风家训》社会调查报告。通过结构化家庭访谈引导、素材分析、报告生成和 AI 痕迹消除，交付真实、完整、低 AI 痕迹的调查报告。

## 核心流程

```
家庭信息采集 → 家风要素提炼 → 报告结构搭建 → 逐章写作 → 人工化处理 → 格式输出
```

## 功能特点

- **状态机控制** — 5 阶段执行状态（intake → outline → writing → humanization → delivery），防止跳过关键步骤
- **结构化访谈** — 内置完整访谈问题库（9 大场景 20+ 问题），引导收集真实家庭故事
- **家风提炼系统** — 从家庭事件中提炼 2-4 个核心价值观（如：坚韧勤学、诚实守信、同舟共济）
- **逐章写作** — 7 章标准结构，每章有明确字数目标和写作规则
- **AI 痕迹消除** — 内置降 AIGC 指引：困惑度提升、突发性提升、句法重构、个人痕迹注入
- **格式规范** — 支持宋体/楷体/黑体、行距 25 磅、页边距 2.5cm 等高校标准格式
- **交付清单** — 12 项质量检查，确保输出可用

## 安装

将 `my-family-tradition-report-skill` 文件夹放入 Codex 的 skills 目录：

```bash
# macOS / Linux
cp -r my-family-tradition-report-skill ~/.codex/skills/

# Windows
Copy-Item -Path "my-family-tradition-report-skill" -Destination "$env:USERPROFILE\.codex\skills\" -Recurse
```

## 使用方法

在 Codex 中告诉助手：

> "使用 my-family-tradition-report skill 完成我的家风家训调查报告"

然后逐步回答助手关于家庭信息的提问即可。

## 技能触发词

当对话中出现以下词语时自动触发：
- 家风家训调查报告、家风报告、家庭传统调查
- 社会实践报告、我的家风、family tradition report
- 需要生成家庭主题的社会调查/实践报告

## 目录结构

```
my-family-tradition-report-skill/
├── SKILL.md                    ← 主技能文件（核心指令）
├── agents/
│   └── openai.yaml            ← UI 元数据
├── references/
│   ├── anti-ai-writing-guide.md       ← 消除 AI 痕迹详细指引
│   ├── family-story-mining.md         ← 家庭故事挖掘方法
│   ├── formatting-standard.md         ← 格式规范细则
│   ├── interview-question-bank.md     ← 访谈问题库（完整版）
│   └── report-writing-guide.md        ← 报告写作详细指南
├── templates/
│   ├── interview-record-template.md   ← 访谈记录表模板
│   ├── questionnaire-template.md      ← 调查问卷模板
│   └── report-template.md             ← 报告全文模板
└── scripts/
    └── generate_report.py             ← DOCX 生成脚本
```

## 参考与致谢

本 skill 的设计参考了以下开源项目：
- [zhuoyu-workshop-skill](https://github.com/handsomeZR-netizen/zhuoyu-workshop-skill) — 学生项目交付工作流
- [humanizer-zh](https://github.com/Weijinchen/humanizer-zh) — 中文去 AI 味处理
- [emarx-skill](https://github.com/TZUKWAN/emarx-skill) — 中文学理思辨论文写作

## License

MIT
