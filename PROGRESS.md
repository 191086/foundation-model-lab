# Progress

Learning progress ledger for the single learner this lab serves. The coding agent
reads this before any learning task and updates it after each session
(AGENTS.md §3). Structure and status values are English; records and reflections
are written primarily in Chinese; technical terms and math symbols stay in English.

## 1. Update Rules

规范来源：AGENTS.md §3.5。以下为同一规则的中文摘要。

- Theory（理论理解）、Derivation（数学推导）、Implementation（独立实现）、Engineering（工程经验）四个维度独立评级，不得合并或折算成单一百分比。
- 不得因为完成课程、读完教材或看完讲解而升级。每次升级必须在 Evidence 列记录证据：推导笔记、通过验证的实现、实验记录或诊断记录。
- 没有证据的维度保持 `—`。`—` 表示尚未评估，不等于 Unfamiliar，不得据此推断。
- 每次学习结束后在 §5 Session Log 记录本次实际进展和下一步任务，即使等级没有变化。
- 不要预先填充未评估的知识点。主题进入学习前沿或经过诊断后再加行。
- Agent 在学习结束时提出修改建议，经学习者确认后写入。

## 2. Mastery Scale

完整标准见 LEARNING.md §3.1。

| Value | Meaning |
|---|---|
| `—` | Not assessed. Diagnose before teaching. Not equivalent to Unfamiliar. |
| Unfamiliar | Cannot state the problem or the key formulation. |
| Familiar | Can summarize the idea and follow a derivation or reference implementation with notes; cannot reproduce unaided. |
| Understood | Can explain, derive, implement, or integrate unaided and debug common failures. |
| Mastered | Can transfer to new problems, validate against baselines, and make explicit design trade-offs. |

## 3. Topic Mastery

下表只标出 profile 中声明的当前学习前沿，全部为未评估状态，不携带任何能力判断。可自由增删。

| Area | Topic | Theory | Derivation | Implementation | Engineering | Evidence | Updated |
|---|---|---|---|---|---|---|---|
| Transformer & LLM | Attention & Multi-Head Attention | — | — | — | — | — | — |
| Transformer & LLM | Transformer Block & Architecture | — | — | — | — | — | — |
| Transformer & LLM | BPE Tokenization | — | — | — | — | — | — |
| RL | MDP, Value Functions & Bellman Equations | — | — | — | — | — | — |
| RL | Policy Gradient & REINFORCE | — | — | — | — | — | — |
| RL | GAE | — | — | — | — | — | — |
| RL | PPO | — | — | — | — | — | — |
| Systems | Distributed Training (DDP / FSDP) | — | — | — | — | — | — |

## 4. Completed Experiments

只做索引，完整记录放在 `experiments/<topic>/README.md`。

| Date | Topic | Experiment | Result Summary | Record |
|---|---|---|---|---|
| — | — | — | — | — |

## 5. Session Log

尚无记录。

格式：

### Session N — YYYY-MM-DD — <Topic>

- 实际做了什么：
- 产生的证据（推导 / 实现 / 实验 / 诊断）：
- 掌握等级变化（无变化也要写"无"）：
- 下一步任务：

## 6. Current Weak Areas

尚未评估。首次诊断后填写。

## 7. Next Tasks

尚无记录。首次学习任务结束后填写。
