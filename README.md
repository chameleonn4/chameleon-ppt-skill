# chameleon-ppt

一个 Agent Skill：把我做 PPT 的要求和流程固定下来，让 AI 助手从第一版起就按我的习惯做。适合组会汇报、开题和研究规划、课程作业展示。

它管的是"做成什么样"和"按什么顺序做"，不绑定制作工具，可以和任何能生成幻灯片的工具一起用。

## 核心要求

- 一页只讲一件事，第一眼就知道看哪里
- 用图说话，图和意思要对得上，没用的元素删掉
- 风格从主题里来，大胆但不硬套
- 说人话，没有 AI 味
- 前后有因果，不东拼西凑
- 数字有出处，没做出来的如实写

## 流程

弄清要求 → 定故事线 → 先做两三页定风格 → 逐页做、逐页看 → 写讲稿 → 对照要求检查 → 按反馈逐条改

## 文件说明

| 路径 | 作用 |
| --- | --- |
| `SKILL.md` | 底线、完整流程和修改规则（Agent 读取的入口） |
| `references/visual-style.md` | 风格、排版、选图、动画和单页检查 |
| `references/wording.md` | 标题、措辞、数字和讲稿的写法 |
| `references/research-talk.md` | 开题类汇报的八个问题，实验、指标和排期怎么设计 |
| `references/feedback.md` | 常见反馈对应的改法 |
| `scripts/check_pptx.py` | 检查字号、字数、套话和讲稿时长 |
| `agents/openai.yaml` | 支持该格式的宿主的界面元数据 |

## 安装

把下面这句话发给你的 Agent，DSH、Codex、Claude Code 都行：

```text
请把 https://github.com/chameleonn4/chameleon-ppt-skill 安装成技能：
克隆到你的技能目录，目录名用 chameleon-ppt，装完确认 SKILL.md、references/ 和 scripts/ 都在。
```

也可以手动克隆到对应目录：

| Agent | 技能目录 |
| --- | --- |
| DSH | `~/.dsh/skills/chameleon-ppt/` |
| Codex | `~/.codex/skills/chameleon-ppt/` |
| Claude Code | `~/.claude/skills/chameleon-ppt/` |

```bash
git clone https://github.com/chameleonn4/chameleon-ppt-skill.git ~/.claude/skills/chameleon-ppt
```

检查脚本需要 Python 3 和 `python-pptx`：

```bash
pip install python-pptx
python scripts/check_pptx.py 我的汇报.pptx --minutes 20
```

## 使用

直接说"用 chameleon-ppt 做一份组会汇报"，或者只说"帮我改这份 PPT"。有新的固定要求时，让 Agent 补进 `references/`。

## License

[MIT](LICENSE) © 2026 chameleonn4
