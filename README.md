# 掘金 Goldminer

调查人物、创作者或公司怎么起家、第一桶金从哪来、谁付钱、如何获客、收入和成本如何演变。

适用于人物赚钱史、创业史、商业化调查、对比多个案例或追查某笔收入。普通人物简介、模仿语气、个人理财建议和泛创业点子不触发。

## 它做什么

- **首笔收入**：从成名前的旧名、早期作品、访谈、客户记录追到第一次付费，区分工资、副业、独立经营与首次盈利。
- **收入曲线**：按主体、币种、时间和口径整理收入数据，工资、副业、公司营收、个人所得与利润分开标示，缺失不补零。
- **人物档案**：公开的成长地、家庭环境、教育经历、早期工作，以及对人生或生意有实际影响的关键关系。
- **商业转折**：按时间写首笔收入、转折和成因，关键事实就近附来源链接；末尾不列问题。

## 档位

| 档位 | 搜索轮次 | 来源数 | 篇幅 |
|---|---|---|---|
| 快速 | 2–3 轮 | 3–5 个 | 约 800–1500 字 |
| 标准（默认） | 4–6 轮 | 6–12 个 | 约 2000–3500 字 |
| 深度 | 按关键证据缺口扩展 | 随材料 | 篇幅随材料 |

## 安装

把 `goldminer/` 目录放到对应 Agent 的 skills 目录：

```bash
# Codex
cp -r goldminer ~/.codex/skills/goldminer

# Claude Code
cp -r goldminer ~/.claude/skills/goldminer
```

也可以直接把 `goldminer.zip` 解压到 skills 目录。

## 目录结构

```
goldminer/
├── SKILL.md                  # 核心指令
├── agents/openai.yaml        # Agent 元数据
├── references/research.md    # 取证手册（深度调查时按需查阅）
└── scripts/check_ledger.py   # 底稿 JSONL 校验脚本（仅建库时使用）
```

## 用法

```
用 goldminer 查一下某某的第一桶金从哪来
```

或指定档位：`用 goldminer 快速看看……` / `用 goldminer 深度调查……`

## 致谢

结构与取证方法参考 [女娲 Nuwa Skill](https://github.com/alchaincyf/nuwa-skill)。
