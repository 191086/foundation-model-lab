# Foundation Model Lab

A personal research and engineering laboratory for foundation models, reinforcement learning, and embodied intelligence.

## 1. Vision

Foundation Model Lab is a long-term learning and research project focused on understanding, implementing, training, and optimizing foundation models from first principles.

The project aims to develop both theoretical understanding and practical engineering capabilities across the entire foundation model lifecycle:

- Mathematical foundations and deep learning.
- Transformer architectures and large language models.
- Model pre-training and supervised fine-tuning.
- Preference optimization and reinforcement learning.
- Reasoning and agentic learning.
- Multimodal foundation models.
- Vision-Language-Action models and embodied intelligence.
- Distributed training and inference systems.

The ultimate goal is to build the capabilities required to research and engineer intelligent systems, from language models to multimodal and embodied foundation models.

## 2. Research Roadmap

The project is organized into several interconnected research areas.

### 2.1 Foundations

Build a rigorous understanding of the mathematical and computational foundations.

- Linear algebra
- Calculus and automatic differentiation
- Probability and statistics
- Optimization
- Deep learning fundamentals
- PyTorch internals

### 2.2 Transformer and LLM

Understand and implement the fundamental components of modern language models.

- Tokenization and BPE
- Embeddings and positional encoding
- Self-attention and multi-head attention
- Transformer architecture
- Normalization and residual connections
- Feed-forward networks and MoE
- Autoregressive language modeling
- Pre-training and scaling laws

### 2.3 Reinforcement Learning

Study reinforcement learning from classical algorithms to modern LLM post-training.

- Multi-armed bandits
- Markov Decision Processes
- Dynamic Programming
- Monte Carlo and Temporal Difference Learning
- DQN and its variants
- Policy Gradient and REINFORCE
- Actor-Critic
- GAE and PPO
- SAC and TD3
- Reward Modeling
- RLHF
- DPO and other preference optimization methods
- GRPO, RLOO, DAPO, and related algorithms

### 2.4 LLM Post-training and Reasoning

Understand how foundation models acquire instruction-following and reasoning capabilities.

- Supervised Fine-tuning
- Preference Data Construction
- Reward Modeling
- Direct Preference Optimization
- Reinforcement Learning for LLMs
- Mathematical Reasoning
- Tool Use and Agentic Learning
- Evaluation and Reward Hacking

### 2.5 Multimodal Foundation Models

Extend language modeling principles to multimodal learning.

- Vision Encoders
- Vision-Language Alignment
- Multimodal Fusion
- Image and Video Understanding
- Vision-Language Models
- Multimodal Post-training

### 2.6 Embodied Intelligence

Explore the transition from perception and reasoning to action.

- Imitation Learning
- Behavior Cloning
- World Models
- Vision-Language-Action Models
- Diffusion Policy
- Action Tokenization
- Embodied Reinforcement Learning
- Robot Foundation Models

### 2.7 Training and Inference Systems

Develop the systems knowledge required to train and serve large-scale models.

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

```text
foundation-model-lab/
├── README.md
├── AGENTS.md
├── pyproject.toml
│
├── foundations/
│   ├── mathematics/
│   ├── deep_learning/
│   └── pytorch/
│
├── models/
│   ├── components/
│   ├── transformer/
│   ├── llm/
│   ├── vlm/
│   ├── vla/
│   └── world_model/
│
├── algorithms/
│   ├── optimization/
│   ├── reinforcement_learning/
│   ├── preference_optimization/
│   ├── llm_rl/
│   └── imitation_learning/
│
├── training/
│   ├── pretraining/
│   ├── sft/
│   ├── preference/
│   ├── reinforcement_learning/
│   ├── multimodal/
│   └── embodied/
│
├── data/
│   ├── tokenization/
│   ├── preprocessing/
│   ├── datasets/
│   └── sampling/
│
├── systems/
│   ├── distributed/
│   ├── inference/
│   ├── rollout/
│   ├── kernels/
│   └── memory/
│
├── environments/
│   ├── classic_control/
│   ├── math_reasoning/
│   ├── code_execution/
│   ├── tool_use/
│   └── robotics/
│
├── applications/
│   ├── reasoning/
│   ├── agent/
│   ├── multimodal/
│   └── embodied_ai/
│
├── evaluation/
│   ├── metrics/
│   ├── benchmarks/
│   ├── reward_evaluation/
│   └── model_evaluation/
│
├── experiments/
│
├── research/
│   ├── papers/
│   ├── notes/
│   ├── derivations/
│   └── reproductions/
│
├── configs/
├── scripts/
└── tests/
    ├── unit/
    ├── integration/
    └── numerical/
```

The repository will evolve incrementally. Directories should be introduced when there is a concrete learning or engineering need rather than created all at once.

## 4. Learning and Implementation Philosophy

This project follows a first-principles learning approach.

### 4.1 Understand Before Implementing

For every important algorithm or model component:

1. Understand the problem it solves.
2. Derive the mathematical formulation.
3. Understand the assumptions and limitations.
4. Explain the mechanism in your own words.
5. Implement it independently.
6. Validate it through experiments.

### 4.2 Implement Core Algorithms from Scratch

The purpose is not merely to use existing libraries, but to understand how the underlying algorithms work.

Important components should be independently implemented, including:

- Attention and Transformer blocks.
- Tokenization algorithms.
- Optimization algorithms.
- REINFORCE, Actor-Critic, GAE, and PPO.
- DPO and GRPO.
- Core training loops.
- Selected distributed training and GPU kernel components.

Mature libraries may be used for infrastructure and comparison, but should not replace the learning objectives of core implementations.

### 4.3 Experimental Validation

An implementation is not considered complete simply because it runs.

Each important experiment should include:

- Mathematical correctness.
- Unit tests and numerical tests.
- Sanity checks.
- Baseline comparisons.
- Performance measurements where applicable.
- Analysis of failure cases.
- Written conclusions.

## 5. AI-Assisted Learning Policy

AI coding agents are used as tutors, technical discussion partners, and reviewers—not as implementation substitutes.

The learner must independently write and understand the core implementation.

Permitted assistance includes:

- Explaining mathematical concepts and algorithms.
- Answering conceptual questions.
- Explaining programming language and library APIs.
- Explaining error messages.
- Providing debugging strategies and diagnostic suggestions.
- Reviewing learner-written code at a conceptual level.
- Suggesting edge cases, invariants, and testing strategies.
- Discussing architecture trade-offs and performance bottlenecks.

Prohibited assistance includes:

- Generating complete implementations of learning objectives.
- Filling in TODOs or unfinished core algorithms.
- Writing pseudocode that directly gives away the implementation.
- Translating an assignment or implementation requirement into working code.
- Directly modifying learner-owned implementation code.
- Refactoring unfinished learning implementations into finished solutions.

See [AGENTS.md](./AGENTS.md) for the detailed rules.

## 6. Experiment Documentation

Every substantial experiment should be reproducible.

An experiment should document:

1. Research question.
2. Background and theoretical basis.
3. Hypotheses.
4. Experimental setup.
5. Implementation decisions.
6. Configuration and hyperparameters.
7. Evaluation metrics.
8. Results.
9. Analysis and conclusions.
10. Limitations and next steps.

## 7. Engineering Principles

- Prefer clarity and correctness over premature optimization.
- Keep algorithms independent from training infrastructure.
- Separate mathematical logic from framework-specific implementations.
- Use explicit configurations for experiments.
- Keep experiments reproducible.
- Add tests for important numerical operations.
- Profile before optimizing.
- Avoid unnecessary abstractions.
- Do not commit model weights, large datasets, or generated artifacts to Git.

## 8. Long-Term Objective

Build a systematic foundation for understanding and engineering foundation models.

The intended progression is:

**Deep Learning → Transformer → LLM → Pre-training → Post-training → Reinforcement Learning → Reasoning and Agents → Multimodal Models → VLA → World Models → Embodied Intelligence**

The project is not intended to be a collection of copied implementations or tutorial notebooks. It is a continuously evolving record of independently acquired knowledge, implementations, experiments, and engineering capabilities.

## 9. Environment Setup

The project uses [uv](https://docs.astral.sh/uv/) for Python and dependency management.

### 9.1 Requirements

- NVIDIA GPU with driver 580 or newer for CUDA 13.0 support.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — it provisions the required Python automatically; no system Python setup is needed.

### 9.2 Quick Start

```bash
# Install uv (see the uv documentation for alternative installation methods)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create the virtual environment and install all dependencies
# (Python 3.14 is downloaded automatically based on .python-version)
uv sync

# Verify the installation
uv run python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

### 9.3 Notes

- `torch` is resolved from PyTorch's CUDA 13.0 index on Linux and Windows. On macOS it falls back to the CPU build from PyPI. The exact versions are pinned in `uv.lock` so `uv sync` reproduces the same environment everywhere.
- This repository intentionally contains no regional package-mirror configuration. If PyPI is slow in your region, configure a mirror in your user-level uv config instead of committing it to the project, for example in `~/.config/uv/uv.toml`:

  ```toml
  [[index]]
  url = "https://pypi.tuna.tsinghua.edu.cn/simple"
  default = true
  ```