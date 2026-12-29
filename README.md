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

### 2.1 Mathematical and Deep Learning Foundations

- Linear Algebra
- Calculus and Automatic Differentiation
- Probability and Statistics
- Numerical Optimization
- Deep Learning Fundamentals
- PyTorch Internals

### 2.2 Transformer and Large Language Models

- Tokenization and BPE
- Embeddings and Positional Encoding
- Self-Attention and Multi-Head Attention
- Transformer Architecture
- Normalization and Residual Connections
- Feed-Forward Networks and MoE
- Autoregressive Language Modeling
- Model Pre-training
- Scaling Laws

### 2.3 Reinforcement Learning

- Multi-Armed Bandits
- Markov Decision Processes
- Dynamic Programming
- Monte Carlo and Temporal Difference Learning
- DQN and Its Variants
- Policy Gradient and REINFORCE
- Actor-Critic
- GAE and PPO
- SAC and TD3
- Reward Modeling
- RLHF and RLVR
- DPO and Other Preference Optimization Methods
- GRPO and Its Variants

### 2.4 LLM Post-training and Reasoning

- Supervised Fine-tuning
- Preference Data Construction
- Reward Modeling
- Direct Preference Optimization
- Reinforcement Learning for LLMs
- Mathematical Reasoning
- Tool Use and Agentic Learning
- Reward Hacking and Training Stability
- Model Evaluation

### 2.5 Multimodal Foundation Models

- Vision Encoders
- Vision-Language Alignment
- Multimodal Fusion
- Image and Video Understanding
- Vision-Language Models
- Multimodal Post-training

### 2.6 Embodied Intelligence

- Imitation Learning
- Behavior Cloning
- World Models
- Vision-Language-Action Models
- Diffusion Policy
- Action Tokenization
- Embodied Reinforcement Learning
- Robot Foundation Models

### 2.7 Training and Inference Systems

- Distributed Data Parallel
- Fully Sharded Data Parallel
- Tensor and Pipeline Parallelism
- Memory Optimization
- Rollout Infrastructure
- GPU Profiling
- CUDA and Triton Kernels
- Efficient Attention
- KV Cache
- Continuous Batching
- Inference Optimization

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
- Autograd and Optimization Components
- REINFORCE, Actor-Critic, GAE, and PPO
- DPO and GRPO
- Selected training algorithms
- Selected CUDA and Triton kernels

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
- Experimental setup
- Implementation decisions
- Configuration and hyperparameters
- Evaluation metrics
- Results
- Baseline comparisons
- Ablation studies where appropriate
- Failure analysis
- Conclusions and limitations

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