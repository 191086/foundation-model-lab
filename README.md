# Foundation Model Lab

**An AI-augmented research and engineering laboratory for foundation models, reinforcement learning, and embodied intelligence.**

Foundation Model Lab is a long-term personal research and engineering project focused on understanding, implementing, training, evaluating, and optimizing foundation models.

It combines first-principles learning, independent algorithm implementation, reproducible experiments, and AI-assisted engineering.

The goal is not simply to learn how to use existing models and frameworks, but to develop the ability to understand their underlying mechanisms, investigate their limitations, and build better intelligent systems.

## 1. Vision

The rapid advancement of AI is changing how software and machine learning systems are developed.

Code generation, debugging, documentation, and many routine engineering tasks are increasingly automated. However, understanding the underlying mechanisms, designing meaningful experiments, evaluating results, and identifying important problems remain essential technical capabilities.

This project follows three principles:

- **Understand deeply:** Develop first-principles understanding of mathematics, algorithms, models, and systems.
- **Build independently:** Independently implement and validate important learning objectives.
- **Leverage AI:** Use AI tools to accelerate research and engineering without outsourcing core reasoning and learning.

The long-term objective is to develop the capabilities required to research and engineer foundation models, from language models to multimodal and embodied intelligence.

## 2. Research Areas

Section order is not learning order. Entry points and pacing are decided from [PROGRESS.md](./PROGRESS.md) and [AGENTS.md §3](./AGENTS.md), not from the numbering below.

Every topic carries a target tier: **Core** (reach Understood), **Advanced** (research topics tied to the Research + Systems positioning; aim for Mastered), or **Survey** (Familiar is enough). Tier definitions and the per-topic matrix are in [docs/competence-targets.md](./docs/competence-targets.md). Only the dimensions relevant to a topic are targeted, and targets never populate `PROGRESS.md`.

### 2.1 Mathematical and Deep Learning Foundations

- Linear Algebra
- Calculus and Automatic Differentiation
- Probability and Statistics
- Numerical Optimization
  - SGD, momentum, Adam / AdamW (decoupled weight decay, choice of β₂)
  - Learning-rate schedules (cosine with warmup), gradient clipping
- Deep Learning Fundamentals
- PyTorch Internals
  - Autograd saved tensors, einsum / einops, dtype and device semantics
  - `torch.compile` as a concept; engineering practice is in §2.8.2

### 2.2 Transformer and Large Language Models

#### 2.2.1 Model Components

- Tokenization and BPE: UTF-8, pre-tokenization, special tokens, encode / decode, compression ratio
- Embeddings and Positional Encoding: RoPE; NoPE as an ablation baseline
- Self-Attention and Multi-Head Attention: causal masking; GQA / MQA; survey of attention alternatives
- Normalization and Residual Connections: RMSNorm; pre-norm vs post-norm
- Feed-Forward Networks (SwiGLU vs SiLU) and MoE
- Transformer Architecture: pre-norm block, weight tying, initialization and hyperparameter conventions

#### 2.2.2 LM Objective and Decoding

- Autoregressive Language Modeling: cross-entropy, numerically stable softmax / cross-entropy, perplexity
- Decoding: greedy, temperature, top-p

#### 2.2.3 Language Model Pre-training Practice

Scope: the recipe for training a language model as a single model — optimizer settings, hyperparameter search, data loading and checkpointing, and architectural ablations. General training-system optimization (mixed precision, activation checkpointing, resource accounting, distributed training) is §2.8.2 and §2.8.4, not this section.

- Optimizer and schedule in practice (theory in §2.1)
- Learning-rate and batch-size tuning; the edge of stability
- Data loading (memory-mapped token files), checkpointing (model + optimizer + step), experiment logging
- Architecture ablation methodology: remove RMSNorm, post-norm, NoPE, SwiGLU vs SiLU, weight tying

#### 2.2.4 Scaling Laws

Prerequisites: FLOPs and memory accounting (§2.8.2 Resource Accounting) and hardware peak performance with measurement methodology (§2.8.1).

- C ≈ 6ND, IsoFLOP profiles, power-law fitting, compute-optimal extrapolation, hyperparameter transfer

#### 2.2.5 Language Model Evaluation

- Perplexity, held-out / benchmark fit, data contamination (downstream task evaluation is in §2.5.7)

### 2.3 Pretraining Data Engineering

- Sources and formats: Common Crawl WARC / WAT / WET; corpus landscape (OpenWebText, C4, DCLM, The Pile, Paloma)
- Text extraction: HTML → text, encoding detection, boilerplate; extraction quality audits
- Filtering: language identification; PII masking (email / phone / IP); harmful content (NSFW / toxic); Gopher quality rules; quality classifiers (reference-page positives); threshold selection
- Deduplication: exact line dedup (hashing); MinHash + LSH fuzzy dedup (Jaccard, bands / rows, clustering); text normalization
- Data mixing and synthetic data (survey)
- Pipeline engineering: multiprocessing, throughput accounting, per-filter discard reporting
- Data quality → LM perplexity experiments (fixed model and training configuration; only the data varies)

### 2.4 Reinforcement Learning

Scope: reinforcement learning methods that are independent of any particular model class. Methods that only make sense on top of a pretrained language model are in §2.5.

- Multi-Armed Bandits
- Markov Decision Processes
- Dynamic Programming
- Monte Carlo and Temporal Difference Learning
- DQN and Its Variants
- Policy Gradient and REINFORCE
- Actor-Critic
- GAE and PPO
- Off-policy Policy Gradient and Importance Sampling (theory): importance-weighted estimators and off-policy correction; bias–variance trade-offs. Trajectory-level importance sampling is unbiased but its variance grows exponentially with horizon. Stepwise / token-level importance sampling reduces that variance by introducing bias — it optimizes a surrogate in which the prefix and suffix come from the old policy — and must not be described as an unbiased variance-reduction method. The LLM-specific instantiations (PPO/GRPO clipping, CISPO, GSPO) are in §2.5.5 and are not re-derived here.
- SAC and TD3

### 2.5 LLM Post-training and Reasoning

Scope: methods defined on top of a pretrained language model. Boundary with §2.4: a method whose gradient has the form E[w(y)·∇log π(y|x)] with weights w computed from sampled rewards is a policy-gradient variant (§2.5.5); a method that replaces the objective with a supervised likelihood over filtered samples, with no negative-signal weighting, is a training paradigm (§2.5.2); a method that defines the objective, reward source, or data form of post-training belongs to §2.5.3 or §2.5.4.

#### 2.5.1 Prompting

- Zero-shot, few-shot, chain-of-thought prompting; the prompt as an RL variable; prompt ablations

#### 2.5.2 Training Paradigms and Data Iteration

- Supervised Fine-tuning
- Rejection Fine-tuning / Expert Iteration: sample → filter → SFT → repeat. The gradient is an unweighted log-likelihood over correct samples with no negative-sample signal; it is not a policy-gradient method.

#### 2.5.3 Feedback Paradigms and Preference-based Post-training

Organized by abstraction level: paradigm → data → model → algorithm.

- Feedback Paradigms: RLHF and RLVR — where the training signal comes from and how the KL-regularized objective is defined; the verifiers used by RLVR are §2.5.4
- Preference Data Construction
- Reward Modeling
- Preference Optimization: DPO and other preference optimization methods

#### 2.5.4 Verifiable Rewards and Graders

- Answer parsing; format reward vs answer reward

#### 2.5.5 Advanced Policy Optimization

- Advantage Estimation and Normalization
  - GRPO: group-relative advantage (group-mean baseline), std normalization, sequence-length normalization
  - Dr. GRPO: removing std normalization; constant loss normalization; the difficulty reweighting a normalizer induces
- Objective Modification
  - MaxRL: a compute-indexed family of sample-based objectives; the pass@k expansion of the likelihood under terminal binary feedback; interpolation from expected-reward RL toward maximum likelihood as sampling compute scales; the corresponding policy-gradient estimator, and why it is an objective change rather than a normalizer change
- Off-policy Instantiations (importance-sampling theory is §2.4; this sub-group only instantiates it for LLMs)
  - PPO/GRPO token-level clipping; CISPO (upper-bound clipping of the importance weight); GSPO (sequence-level geometric-mean reweighting with clipping)

#### 2.5.6 RL for LLMs: Pipeline Engineering

- Pipeline: rollout → grade → update
- Training-loop engineering: response masks, per-token log-probabilities and entropy, loss aggregation, gradient accumulation, zero-advantage pruning
- Rollout infrastructure (vLLM serving, weight synchronization) is in §2.8.5

#### 2.5.7 Reasoning, Agents, and Evaluation

- Mathematical Reasoning
- Tool Use and Agentic Learning
- Reward Hacking, Training Stability, and Experimental Rigor (multi-seed runs, variance reporting)
- Downstream Evaluation: GSM8K-style accuracy, pass@k
- Safety Alignment (survey; extension knowledge, not an independent direction)

### 2.6 Multimodal Foundation Models

- Vision Encoders
- Vision-Language Alignment
- Multimodal Fusion
- Image and Video Understanding
- Vision-Language Models
- Multimodal Post-training

### 2.7 Embodied Intelligence

- Imitation Learning
- Behavior Cloning
- World Models
- Vision-Language-Action Models
- Diffusion Policy
- Action Tokenization
- Embodied Reinforcement Learning
- Robot Foundation Models

### 2.8 Training and Inference Systems

#### 2.8.1 GPU Architecture and Performance

Hardware principles and measurement methodology. Optimization techniques are §2.8.2; kernel implementations are §2.8.3.

- Accelerator architecture: memory hierarchy (HBM / SRAM), SIMT and warps, Tensor Cores, bandwidth vs compute; TPU overview
- Roofline model and arithmetic intensity
- Benchmarking methodology: warmup, synchronization, variance; forward / backward / step timing
- Profiling tools: Nsight Systems, NVTX ranges, memory profiler

#### 2.8.2 Training Optimization

General training-system optimization for a single device. The language-model-specific recipe is §2.2.3; multi-device training is §2.8.4.

- Resource Accounting: parameter count, FLOPs, memory (parameters, activations, gradients, optimizer state), MFU, training-time estimation; peak hardware figures and measurement come from §2.8.1
- Mixed Precision: fp16 / bf16 / tf32, autocast, loss scaling, accumulation precision, master weights
- Activation Checkpointing: recomputation, recursive strategies, memory–compute trade-offs
- Compilation and Fusion: `torch.compile`, saved tensors, operator fusion
- End-to-end Training Optimization: combining the above under a compute budget and measuring the gain

#### 2.8.3 GPU Kernels

- CUDA and Triton Kernels
- FlashAttention-2: tiling, online softmax, logsumexp, backward recomputation
- Fused Kernels: fused AdamW, fused LM head + cross-entropy
- Efficient Attention variants (survey)

#### 2.8.4 Distributed Training

- Communication Primitives: NCCL, all-gather / reduce-scatter / all-reduce, ring algorithms, cost model
- Data Parallel: naive DDP → flat gradients → overlap with backward
- Optimizer State Sharding (ZeRO-1) and Fully Sharded Data Parallel
- Tensor and Pipeline Parallelism; Expert Parallelism
- Parallelism Analysis: communication vs compute bottlenecks, 2D (FSDP + TP), critical batch size

#### 2.8.5 Inference and Rollout

- Inference Optimization: KV Cache, PagedAttention, Continuous Batching
- Speculative Decoding and Quantization (survey)
- Rollout Infrastructure: vLLM serving, training↔inference weight synchronization

## 3. Repository Structure

The project uses a `src` layout: all runnable code lives in the installable
package `fml` (short for Foundation Model Lab), and tests import it as `import fml`.

```text
foundation-model-lab/
├── README.md
├── AGENTS.md
├── LEARNING.md
├── PROGRESS.md                   # per-topic × per-dimension mastery, session log, next tasks
├── profile/
│   └── learner-profile.md        # learner background, goals, preferences, constraints
├── pyproject.toml
│
├── src/
│   └── fml/                       # installable package (`import fml`)
│       ├── foundations/           # mathematics, deep_learning, pytorch
│       ├── models/                # components, transformer, llm, vlm, vla, world_model
│       ├── algorithms/            # optimization, reinforcement_learning, preference_optimization, llm_rl, imitation_learning
│       ├── training/              # pretraining, sft, preference, reinforcement_learning, multimodal, embodied
│       ├── data/                  # tokenization, preprocessing, datasets, sampling
│       ├── systems/               # distributed, inference, rollout, kernels, memory
│       ├── environments/          # classic_control, math_reasoning, code_execution, tool_use, robotics
│       ├── applications/          # reasoning, agent, multimodal, embodied_ai
│       └── evaluation/            # metrics, benchmarks, reward_evaluation, model_evaluation
│
├── tests/                         # unit / integration / numerical tests
├── experiments/                   # experiment scripts, configs, and records
├── docs/                          # long-form documentation
└── research/                      # papers, notes, derivations, reproductions
```

The package skeleton above is pre-created; code is added incrementally when there is a concrete learning or engineering need rather than written all at once.

Directory creation principle: create a module only when a concrete implementation has an independent need to be maintained, reused, or tested. Entries added to the research-area map (Section 2) never by themselves justify a new directory.

Scope notes for existing packages: `data/preprocessing` covers text extraction, filtering, and deduplication for pretraining data; `systems/memory` covers mixed precision and activation checkpointing; `systems/kernels` covers FlashAttention-2 and fused kernels; `algorithms/llm_rl` covers GRPO variants, MaxRL, and off-policy reweighting. Benchmarking harnesses, profiling wrappers, and resource-accounting calculators have no home yet; create `systems/performance/` when the first concrete need appears.

### 3.1 Development Commands

The environment is managed with [uv](https://docs.astral.sh/uv/). `uv sync` creates `.venv`, installs
dependencies, and installs `fml` in editable mode so code changes apply immediately.

```bash
uv sync                      # install dependencies + editable fml package
uv run pytest                # run tests
uv run ruff check .          # lint
uv run ruff format .         # format
uv run ruff check --fix .    # auto-fix lint issues (imports, pyupgrade, ...)
```

Always run Python through `uv run` so the correct interpreter and the `fml` package are used.

## 4. Learning and Research Methodology

### 4.1 First-Principles Understanding

For every important algorithm or model component:

1. Understand the problem it solves.
2. Study the mathematical foundations.
3. Derive the important equations.
4. Understand its assumptions and limitations.
5. Explain the mechanism independently.
6. Implement and validate the core logic.
7. Compare the results with established baselines.

The objective is to develop the ability to reason about algorithms, not merely memorize their implementations.

### 4.2 Independent Implementation

Important learning objectives should be implemented independently.

Examples include:

- BPE Tokenizer
- Attention and Transformer Blocks
- Numerically stable softmax / cross-entropy; AdamW and learning-rate schedules
- Autograd components
- REINFORCE, Actor-Critic, GAE, and PPO; off-policy importance-sampling estimators
- DPO; GRPO and its advantage-normalization variants; MaxRL's objective modification; off-policy reweighting and clipping
- MinHash + LSH deduplication
- Resource accounting derivations (FLOPs, memory, MFU, communication cost)
- Ring all-reduce, naive DDP gradient synchronization, and pedagogical parameter / optimizer-state sharding — each run across multiple processes with correctness tests. A production-grade FSDP is not an independent-implementation target; integrating FSDP2 is engineering work.
- Selected CUDA and Triton kernels, including FlashAttention-2
- Scaling-law fitting methodology

Independent implementation is a learning method, not a requirement to reinvent every component of the modern AI ecosystem.

Mature libraries should be used when they are the appropriate engineering choice. Their behavior, assumptions, and limitations should still be understood.

### 4.3 AI-Augmented Engineering

AI tools are an integral part of the development workflow.

They may be used to:

- Explain mathematical concepts and algorithms.
- Explore research papers and technical documentation.
- Investigate unfamiliar codebases.
- Explain APIs and framework internals.
- Diagnose errors and suggest debugging strategies.
- Review learner-written implementations.
- Generate non-core infrastructure when appropriate.
- Assist with experiment analysis and documentation.
- Identify edge cases and potential failure modes.
- Improve development efficiency.

However, AI assistance must not replace the learner's responsibility for understanding, implementing, and validating core learning objectives.

See [AGENTS.md](./AGENTS.md) for the detailed AI usage policy.

Before any learning task, the agent calibrates to the learner's background and assessed progress (see [AGENTS.md §3](./AGENTS.md), [profile/learner-profile.md](./profile/learner-profile.md), and [PROGRESS.md](./PROGRESS.md)).

## 5. Experimental Research

An implementation is not considered complete simply because it runs.

Substantial experiments should include:

- Research question
- Theoretical background
- Hypotheses
- Success criteria defined before running
- Experimental setup
- Implementation decisions
- Configuration and hyperparameters
- Evaluation metrics
- Results
- Baseline comparisons
- Ablation studies where appropriate
- Failure analysis
- Conclusions and limitations
- Seed count and variance across runs for stochastic results, including failed runs
- Compute and wall-clock budget for every reported result

Experiments should be reproducible whenever practical.

### Research Quality Standards

- Validate mathematical correctness.
- Use numerical tests and sanity checks.
- Compare against meaningful baselines.
- Report both successful and unsuccessful experiments.
- Distinguish observed results from hypotheses.
- Avoid unsupported performance claims.
- Document hardware, software versions, and relevant configurations.

## 6. Open Source and Technical Contributions

This repository is also a public record of technical growth and engineering work.

The project aims to contribute to the broader open-source ecosystem through:

- Independent implementations of foundational algorithms.
- Reproducible research and paper implementations.
- Technical benchmarks and performance analysis.
- Bug reports and minimal reproductions.
- Documentation improvements.
- Tests and correctness fixes.
- Contributions to established foundation model projects.

Potential upstream communities include:

- Hugging Face Transformers and TRL
- veRL
- OpenRLHF
- vLLM
- PyTorch
- Other relevant LLM, RL, and embodied AI projects

The priority is meaningful technical contributions rather than maximizing repository count, commit count, or GitHub stars.

## 7. Engineering Principles

- Prefer correctness and clarity over premature optimization.
- Separate algorithms from training infrastructure.
- Separate mathematical logic from framework-specific implementations.
- Use explicit configurations for experiments.
- Keep experiments reproducible.
- Add tests for important numerical operations.
- Profile before optimizing.
- Use mature libraries where appropriate.
- Understand critical dependencies rather than treating them as black boxes.
- Use AI to accelerate engineering while retaining technical ownership.
- Do not commit model weights, large datasets, or generated artifacts to Git.

## 8. Long-Term Roadmap

The intended progression is:

**Deep Learning → Transformer → LLM → Pre-training → Post-training → Reinforcement Learning → Reasoning and Agents → Multimodal Models → VLA → World Models → Embodied Intelligence**

Training systems and engineering capabilities develop alongside this progression.

The roadmap is not a rigid sequence. Research questions, experimental results, and advances in the field may change priorities.

Entry points and pacing are determined adaptively from [PROGRESS.md](./PROGRESS.md): stages already Mastered in the dimensions a task needs are skipped rather than repeated.

## 9. Success Criteria

The success of this project is measured by demonstrated capabilities rather than the amount of code or documentation produced.

Key indicators include:

- Ability to independently derive and implement important algorithms.
- Ability to train and evaluate models.
- Ability to reproduce and critically analyze research results.
- Ability to diagnose complex model and system failures.
- Ability to design meaningful experiments.
- Ability to improve training or inference efficiency.
- Quality and reproducibility of public research artifacts.
- Meaningful contributions to established open-source projects.

Ultimately, Foundation Model Lab is intended to become a continuously evolving body of independently acquired knowledge, validated experiments, engineering implementations, and open-source contributions.

**Learn deeply. Build independently. Leverage AI. Contribute openly.**