# Mathematical Notation

Lab-wide conventions for mathematical notation. This file is the single source of
truth for every formula written by the agent or recorded in the lab: agent replies,
knowledge notes, derivations, and experiment records (AGENTS.md §12). Code
identifiers and tensor-shape axis names are out of scope.

标题、结构与类别标签用英文；说明用中文；术语与公式用英文。

## Usage

- 优先级：本文件高于任何来源原文的写法。读论文或教材时遇到不同的写法，在笔记里转写为本文件的符号，并对照 §7 Source Mapping。直接引用原文公式时保留原写法并注明出处。
- 只登记已进入学习前沿（`PROGRESS.md`）的符号。新主题到来时再添加，未用到的算法不预先填充。
- 本文件没有定义的符号：首次出现处必须定义。同一文档内不得一符两义；确实需要复用时加 `\text` 下标，并在 §6 登记。
- 修订由学习者确认后进行，并在 Changes 中记录一行，便于回溯旧笔记使用的写法。
- 每条规则、每个符号都带类别标签，用来区分领域惯例与本 lab 的自定改名：

| Class | Meaning |
|---|---|
| `通行` | 多数来源一致，领域内通用 |
| `来源` | 沿用某一主来源的写法，领域内并不统一 |
| `lab 自定` | 为了跨领域不重名而改的名，或本 lab 新引入的记号；读论文时需对照 §7 |

## 1. General Conventions

规则编号（G1、G2 …）供校对时引用。

### 1.1 Rendering

- **G1** 所有公式写成 `$...$` 或 `$$...$$`，不用 Unicode 字符拼凑公式（AGENTS.md §12）。`通行`
- **G2** Markdown 表格单元格内不写裸竖线，否则会被当作分栏：条件写 `\mid`，基数与绝对值写 `\vert`。`lab 自定`
- **G3** 需要在正文里引用的关键等式用 `\tag{}` 编号。`lab 自定`

### 1.2 Fonts and Object Types

- **G4** 按对象类型选字体。`通行`

| Type | Font | Example |
|---|---|---|
| 标量、函数值、超参数 | 小写斜体 | $x$、$\gamma$、$\eta$ |
| 向量 | 小写粗体 | $\mathbf{x}$、$\boldsymbol{\theta}$ |
| 矩阵与高阶张量 | 大写粗体 | $\mathbf{W}$、$\mathbf{X}$ |
| 集合 | 花体 | $\mathcal{S}$、$\mathcal{A}$、$\mathcal{V}$ |
| 数集 | 黑板粗体 | $\mathbb{R}$、$\mathbb{N}$ |
| 随机变量 | 大写非粗体斜体 | $S_t$、$A_t$、$R_t$、$G_t$ |
| 整数尺寸常量 | 大写斜体 | $B$、$T$、$L$、$H$、$N$ |

- **G5** 随机变量大写，它的取值用对应的小写，两者带同一个时间下标：$S_{t+1}$ 是随机变量，$s_{t+1}$ 是它的一个取值。`来源`（大小写约定来自 S&B）
- **G6** 矩阵与高阶张量用同一种字体，靠首次出现时写明的形状区分。`lab 自定`
- **G7** 随机变量与整数尺寸常量都是大写斜体，靠"一符一义"区分：同一文档内一个大写字母只能表示其中一种对象。`lab 自定`

### 1.3 Operators

- **G8** 期望用方括号，下标写明随机性来源：$\mathbb{E}_{\pi}[\cdot]$、$\mathbb{E}_{x \sim p}[\cdot]$；不用圆括号。`通行`
- **G9** 条件用 `\mid`；概率用 $\Pr(\cdot)$；方差与协方差用 $\operatorname{Var}[\cdot]$、$\operatorname{Cov}[\cdot]$。`通行`
- **G10** 定义用 $\triangleq$；推导链用 `=`，多步推导放在 `aligned` 环境中按等号对齐；$\approx$ 与 $\propto$ 按常义。`lab 自定`（S&B 的定义符号是 $\doteq$）
- **G11** 转置用 $^{\top}$，不用 $^T$，因为 $T$ 已表示序列长度与回合步数。`通行`
- **G12** 逐元素乘 $\odot$，内积 $\langle \cdot, \cdot \rangle$，范数 $\lVert \cdot \rVert_2$、$\lVert \cdot \rVert_F$，对数 $\log$ 与指数 $\exp$ 取自然底。`通行`
- **G13** 估计量戴帽子：$\hat{A}_t$、$\hat{v}(s_t, \mathbf{w})$。`通行`

### 1.4 Indices and Subscripts

- **G14** 时间步与 token 位置都用 $t$，从 $0$ 起，范围 $t = 0, \dots, T-1$。`来源`（S&B）
- **G15** RL 的取值一律带时间下标：$s_t$、$a_t$、$r_{t+1}$、$s_{t+1}$。不写不带时间的 $s$、$a$、$r$，也不用撇号 $s'$。"对所有状态成立"写成"对所有 $t$ 和所有 $s_t \in \mathcal{S}$"；求和下标同样带时间，如 $\sum_{a_t}$ 遍历所有 $a_t \in \mathcal{A}$。`lab 自定`（S&B 的取值不带时间，下一状态写 $s'$；GAE、PPO 论文的取值带时间下标）

  $v_{\pi}(s_t)$ 里的 $t$ 说明的是这个取值出现在第几步，不是 $v_{\pi}$ 的自变量：环境动态不随时间变化时，$v_{\pi}$ 在每一步都是同一个函数。

- **G16** 文字下标用 `\text{}`：$d_{\text{model}}$、$\pi_{\boldsymbol{\theta}_{\text{old}}}$。`通行`
- **G17** 优化迭代步用 $k$，与时间下标 $t$ 分开。`lab 自定`（Adam 论文用 $t$）
- **G18** 求和与分量的哑标 $i$、$j$、$k$、$l$ 只在局部作用域内有效，不受"一符一义"约束，只需与同式的其他下标不重名。`lab 自定`

## 2. Foundations

只列当前前沿主题用到的符号。

| Symbol | Meaning | Class / Source |
|---|---|---|
| $\mathbb{E}_{x \sim p}[\cdot]$ | 对分布 $p$ 下的 $x$ 求期望，是期望的一般形式 | `通行` |
| $p(x)$、$p(y \mid x)$ | 概率质量或密度；RL 中 $p$ 专指环境动态（§3.1） | `通行` |
| $\nabla_{\boldsymbol{\theta}} f$、$\frac{\partial f}{\partial x}$ | 梯度、偏导 | `通行` |
| $\operatorname{softmax}(\cdot)$、$\log$、$\exp$ | softmax、自然对数、自然指数 | `通行` |
| $\boldsymbol{\theta}$ | 待优化的全部参数 | `通行` |
| $\eta$ | 学习率，含表格型方法的 step size | `lab 自定`（Adam 论文与 S&B 用 $\alpha$） |
| $\mathcal{L}$ | 待最小化的损失 | `通行` |
| $J$ | 待最大化的目标 | `通行` |
| $B$ | 一个 batch 中的样本数 | `通行` |
| $k$ | 优化迭代步 | `lab 自定` |
| $\mathbf{g}$、$\nabla_{\boldsymbol{\theta}} \mathcal{L}$ | 梯度向量 | `通行` |

## 3. Reinforcement Learning

RL 以 Sutton & Barto（2nd ed.，下称 S&B）为基准；S&B 没有定义的量沿用 GAE 与 PPO 论文的写法。
有一处刻意不跟 S&B：取值符号一律带时间下标（G15），与 GAE、PPO 论文一致。
本节只说明符号含义。Bellman 方程及其展开、policy gradient theorem、GAE 估计量的形式等推导结果
属于学习者的 Derivation 目标，不写在这里。

### 3.1 MDP and Value Functions

| Symbol | Meaning | Class / Source |
|---|---|---|
| $t$、$T$ | 时间步，以及回合的步数：$t = 0, \dots, T-1$ | `来源`（S&B ch. 3）；$T$ 同时表示序列长度是 `lab 自定` |
| $S_t$、$A_t$、$R_{t+1}$ | 时刻 $t$ 的状态与动作，以及执行 $A_t$ 之后收到的奖励，均为随机变量 | `来源`（S&B ch. 3） |
| $s_t$、$a_t$、$r_{t+1}$、$s_{t+1}$ | 对应的取值，一律带时间下标（G15）；$r_{t+1}$ 与 $s_{t+1}$ 是执行 $a_t$ 之后的奖励与下一状态的取值 | `lab 自定`（S&B 写作 $s$、$a$、$r$、$s'$） |
| $\mathcal{S}$、$\mathcal{A}$、$\mathcal{R}$ | 状态集、动作集、奖励集 | `来源`（S&B ch. 3） |
| $\pi(a_t \mid s_t)$ | 策略：在状态 $s_t$ 下选择动作 $a_t$ 的概率 | `来源`（S&B；带时间下标是 `lab 自定`） |
| $\pi_{\boldsymbol{\theta}}(a_t \mid s_t)$ | 参数化策略，参数为 $\boldsymbol{\theta}$ | `来源`（S&B ch. 13、PPO） |
| $\pi_{\boldsymbol{\theta}_{\text{old}}}$ | 采样所用的旧策略 | `来源`（PPO） |
| $\pi_*$ | 最优策略 | `来源`（S&B ch. 3） |
| $p(s_{t+1}, r_{t+1} \mid s_t, a_t)$ | 环境的动态：在 $s_t$ 执行 $a_t$ 后转到 $s_{t+1}$ 且奖励为 $r_{t+1}$ 的联合密度 | `来源`（S&B ch. 3；带时间下标是 `lab 自定`） |
| $p(s_{t+1} \mid s_t, a_t)$ | 状态转移密度 | `来源`（S&B ch. 3） |
| $\gamma$ | 折扣因子，$\gamma \in [0, 1]$ | `通行` |
| $G_t$、$g_t$ | 折扣回报及其取值 | `来源`（S&B ch. 3） |
| $v_{\pi}(s_t)$、$q_{\pi}(s_t, a_t)$ | 状态值函数、动作值函数 | `来源`（S&B；带时间下标是 `lab 自定`） |
| $v_*(s_t)$、$q_*(s_t, a_t)$ | 最优状态值函数、最优动作值函数 | `来源`（S&B；带时间下标是 `lab 自定`） |
| $\mathbb{E}_{\pi}[\cdot]$ | 从当前状态起遵循策略 $\pi$ 的期望，随机性来自 $\pi$ 与环境动态 $p$ | `来源`（S&B ch. 3） |
| $A_{\pi}(s_t, a_t)$ | 优势函数 | `来源`（S&B；带时间下标是 `lab 自定`） |

### 3.2 Policy Gradient and REINFORCE

| Symbol | Meaning | Class / Source |
|---|---|---|
| $J(\boldsymbol{\theta})$ | 由策略参数决定的性能目标，待最大化 | `通行` |
| $\tau$ | 轨迹：状态、动作、奖励交替组成的序列 | `来源`（Spinning Up） |
| $\mathbb{E}_{\tau \sim \pi_{\boldsymbol{\theta}}}[\cdot]$ | 轨迹级期望：策略为 $\pi_{\boldsymbol{\theta}}$ 时采到的轨迹上的期望 | `来源`（Spinning Up） |
| $b(s_t)$ | 基线：只依赖状态的函数，用来降低梯度估计的方差 | `通行` |
| $\nabla_{\boldsymbol{\theta}} \log \pi_{\boldsymbol{\theta}}(a_t \mid s_t)$ | 对数策略的梯度 | `通行` |

### 3.3 GAE and PPO

| Symbol | Meaning | Class / Source |
|---|---|---|
| $\hat{v}(s_t, \mathbf{w})$、$\mathbf{w}$ | 近似值函数及其参数，即 critic 的参数 | `来源`（S&B） |
| $\hat{A}_t$ | 优势的估计量 | `来源`（GAE、PPO） |
| $\delta_t$ | TD 误差 | `来源`（S&B；GAE 论文写作 $\delta_t^V$） |
| $\lambda$ | GAE 的衰减参数，$0 \le \lambda \le 1$ | `来源`（GAE） |
| $\hat{\mathbb{E}}_t[\cdot]$ | 对样本求的经验均值 | `来源`（PPO） |
| $\rho_t$ | 重要性采样比率：同一动作在新策略与旧策略下的概率之比 | `lab 自定`（S&B ch. 5 的比率用 $\rho$；PPO 论文用 $r_t(\theta)$） |
| $\epsilon_{\text{clip}}$ | PPO 的截断范围 | `lab 自定`（PPO 论文用 $\epsilon$） |
| $\operatorname{clip}(x, l, u)$ | 把 $x$ 截断到区间 $[l, u]$ | `来源`（PPO） |
| $J^{\text{CLIP}}(\boldsymbol{\theta})$ | PPO 的截断代理目标，待最大化 | `lab 自定`（PPO 论文写作 $L^{\text{CLIP}}(\theta)$） |
| $c_1$、$c_2$ | PPO 目标里值函数损失与熵奖励项的系数 | `来源`（PPO） |

## 4. Transformer and LLM

| Symbol | Meaning | Class / Source |
|---|---|---|
| $B$ | 一个 batch 中的序列数 | `通行` |
| $T$、$t$ | 序列长度（token 数）与 token 位置，$t = 0, \dots, T-1$ | `lab 自定`（Vaswani 用 $n$；GPT-3 用 $n_{\text{ctx}}$） |
| $d$ | 模型维度，即 residual stream 的宽度 | `通行`（Vaswani、GPT-3 全写作 $d_{\text{model}}$） |
| $d_{\text{ff}}$ | FFN 中间层的维度 | `来源`（Vaswani） |
| $d_k$、$d_v$ | 每个 head 的 query、key 维度与 value 维度 | `来源`（Vaswani） |
| $H$ | attention 的头数 | `lab 自定`（Vaswani 用 $h$） |
| $L$、$\ell$ | 层数与层下标 | `lab 自定`（Vaswani 用 $N$） |
| $\mathcal{V}$、$\vert \mathcal{V} \vert$ | 词表，即 token 的集合，及其大小 | `lab 自定` |
| $x_t$ | 位置 $t$ 的 token，$x_t \in \mathcal{V}$ | `通行` |
| $\mathbf{X}$ | 一个 batch 的表示，$\mathbf{X} \in \mathbb{R}^{B \times T \times d}$ | `lab 自定` |
| $\mathbf{Q}$、$\mathbf{K}$、$\mathbf{V}$ | query、key、value；用粗体，区别于非粗体的 $V$ 与 $v_{\pi}$ | `来源`（Vaswani） |
| $\mathbf{W}^{Q}$、$\mathbf{W}^{K}$、$\mathbf{W}^{V}$、$\mathbf{W}^{O}$ | attention 的投影矩阵 | `来源`（Vaswani） |
| $\boldsymbol{\gamma}$、$\boldsymbol{\beta}$ | 归一化层的缩放参数与平移参数，是向量 | `lab 自定`（LayerNorm、RMSNorm 原文用 $g$；BatchNorm 用 $\gamma$、$\beta$） |
| $\mathbf{Z}$ | logits，$\mathbf{Z} \in \mathbb{R}^{B \times T \times \vert \mathcal{V} \vert}$ | `lab 自定` |
| $\mathcal{L}_{\text{CE}}$ | 交叉熵损失 | `通行` |
| $\operatorname{PPL}$ | 困惑度 | `通行` |
| $(x, y)$ | BPE 的一条 merge 规则：把相邻的符号 $x$ 与 $y$ 合并为 $xy$ | `lab 自定` |

## 5. Training Systems

| Symbol | Meaning | Class / Source |
|---|---|---|
| $P$、$i$ | 数据并行进程数（world size）与进程下标，$i = 0, \dots, P-1$ | `lab 自定`（Megatron-LM 用 $n$ 表示 GPU 总数、$d$ 表示数据并行度） |
| $\boldsymbol{\theta}_i$ | 进程 $i$ 持有的参数或参数分片 | `lab 自定` |
| $\mathbf{g}_i$、$\bar{\mathbf{g}}$ | 进程 $i$ 的本地梯度、所有进程的平均梯度 | `lab 自定` |
| $B / P$ | 每个进程的本地 batch 大小 | `lab 自定` |
| all-reduce、reduce-scatter、all-gather | 集合通信原语，用文字记号 | `通行` |
| $t_{\text{comm}}$、$t_{\text{fwd}}$、$t_{\text{bwd}}$ | 通信、前向、反向的耗时；$t$ 加文字下标，区别于时间下标 | `lab 自定` |
| $N$、$D$、$C$ | 参数量、训练 token 数、训练 FLOPs | `来源`（Kaplan et al. 2020） |
| $\operatorname{MFU}$ | 模型 FLOPs 利用率 | `通行` |

## 6. Conflicts and Reserved Symbols

### 6.1 Resolved Conflicts

同一写法在来源里有不同含义，或不同来源为同一个量用了不同符号时，按下表处理。

| Symbol | Meaning in This Lab | Renamed From |
|---|---|---|
| $T$ | 序列长度与回合步数共用 | Vaswani 的 $n$、GPT-3 的 $n_{\text{ctx}}$ |
| $L$、$H$ | Transformer 层数、attention 头数 | Vaswani 的 $N$、$h$ |
| $\mathcal{V}$、$\vert \mathcal{V} \vert$ | 词表及其大小；不单独使用 $V$ | 让位给 value 矩阵 $\mathbf{V}$ 与值函数 $v_{\pi}$ |
| $N$、$D$、$C$ | 参数量、训练 token 数、训练 FLOPs | 沿用 Kaplan et al. 2020 |
| $t$、$k$ | 时间下标、优化迭代步 | Adam 论文的迭代步用 $t$ |
| $\eta$ | 学习率 | Adam 论文与 S&B 的 $\alpha$ |
| $s_t$、$a_t$、$r_{t+1}$、$s_{t+1}$ | RL 的取值，一律带时间下标；不用 $s$、$s'$ | S&B 的 $s$、$a$、$r$、$s'$ |
| $\gamma$、$\boldsymbol{\gamma}$ | 折扣因子（标量）、归一化层的缩放参数（向量） | LayerNorm、RMSNorm 原文的 $g$ |
| $\beta$、$\beta_1$、$\beta_2$ | KL 正则系数、Adam 的一阶与二阶矩衰减率；Adam 的必须带下标 | — |
| $\lambda$、$\lambda_{\text{wd}}$ | GAE 的衰减参数、weight decay | PyTorch `torch.optim.AdamW` 文档的 $\lambda$ |
| $\epsilon$ | 不带限定时只表示数值稳定常数；其余带下标，如 $\epsilon_{\text{clip}}$、$\epsilon_{\text{greedy}}$ | PPO 论文的 $\epsilon$ |
| $\rho_t$ | 重要性采样比率 | PPO 论文的 $r_t(\theta)$，与奖励的取值冲突 |
| $v_{\pi}$、$q_{\pi}$、$A_{\pi}$ | 值函数与优势函数，小写加下标 | Spinning Up 的 $V^{\pi}$、$Q^{\pi}$、$A^{\pi}$ |
| $\boldsymbol{\theta}$、$\mathbf{w}$ | 策略参数、值函数参数 | 沿用 S&B |
| $\mathcal{L}$、$J$ | 待最小化的损失、待最大化的目标 | — |
| $P$ | 数据并行进程数 | Megatron-LM 的 $n$；ZeRO 的 $K$ 是 optimizer 状态的内存倍率，不能借用 |

### 6.2 Reserved

以下量尚未进入学习前沿，但来源里的常用字母已被占用。学到时先在本文件登记符号，再写笔记。

| Quantity | Letter Taken By | Status |
|---|---|---|
| 解码温度 | $T$（序列长度） | 待指定 |
| 组大小（GRPO） | $G$（回报） | 待指定 |

## 7. Source Mapping

读论文或教材时的对照表，按来源排列。只收录已对照来源核对过的条目。

| Source | Source Notation | Lab Notation |
|---|---|---|
| Sutton & Barto, 2nd ed. | $s$、$a$、$r$、$s'$（不带时间的取值） | $s_t$、$a_t$、$r_{t+1}$、$s_{t+1}$ |
| Sutton & Barto, 2nd ed. | $\alpha$（step size） | $\eta$ |
| Sutton & Barto, 2nd ed. | $\doteq$ | $\triangleq$ |
| Adam（Kingma & Ba 2014） | $\alpha$、$t$（迭代步） | $\eta$、$k$ |
| PPO（Schulman et al. 2017） | $r_t(\theta)$ | $\rho_t$ |
| PPO | $\epsilon$ | $\epsilon_{\text{clip}}$ |
| PPO | $L^{\text{CLIP}}(\theta)$ | $J^{\text{CLIP}}(\boldsymbol{\theta})$ |
| GAE（Schulman et al. 2015） | $V(s_t)$、$\delta_t^V$、$r_t$ | $v_{\pi}(s_t)$、$\delta_t$、$r_{t+1}$ |
| Spinning Up（OpenAI） | $V^{\pi}(s)$、$Q^{\pi}(s, a)$、$A^{\pi}(s, a)$ | $v_{\pi}(s_t)$、$q_{\pi}(s_t, a_t)$、$A_{\pi}(s_t, a_t)$ |
| Vaswani et al. 2017 | $n$、$h$、$N$、$d_{\text{model}}$ | $T$、$H$、$L$、$d$ |
| GPT-3（Brown et al. 2020） | $n_{\text{ctx}}$、$n_{\text{layers}}$、$n_{\text{params}}$ | $T$、$L$、$N$ |
| LayerNorm（Ba et al. 2016）、RMSNorm（Zhang & Sennrich 2019） | $g$、$b$ | $\boldsymbol{\gamma}$、$\boldsymbol{\beta}$ |
| PyTorch `torch.optim.AdamW` 文档 | $\gamma$（learning rate）、$\lambda$（weight decay） | $\eta$、$\lambda_{\text{wd}}$ |
| Megatron-LM（Narayanan et al. 2021） | $n$（GPU 总数）、$d$（数据并行度） | $P$、$P$ |

## Changes

| Date | Change |
|---|---|
| 2027-01-02 | 初版：通用规则，Foundations、RL、Transformer and LLM、Training Systems 符号表，冲突消歧与来源映射。 |
| 2027-01-02 | RL 的取值改为一律带时间下标（G5、G13、G15、§3、§6.1、§7），不再用 $s$、$s'$。 |
