# Competence Targets

Target tiers for the topics listed in [README.md §2](../README.md). This file is a planning
artifact: it states what each topic should eventually reach. It never populates
[PROGRESS.md](../PROGRESS.md), and no level is assigned to any topic without evidence recorded
there (AGENTS.md §3.5).

## 1. Tiers

| Tier | Meaning | Default target |
|---|---|---|
| Core | Foundation of the lab. | The **relevant** dimensions reach Understood: explain, derive, implement or integrate unaided and debug common failures. Mastered is not required. |
| Advanced | Research topics tied to the Research + Systems positioning. | The **relevant** dimensions aim for Mastered: transfer to new problems, validate against baselines, make explicit trade-offs. |
| Survey | Know what it is, when to use it, and where it fails. | Familiar: use the existing tool correctly. |

Rules:

- Dimensions are the four defined in LEARNING.md §3.1 (Theory, Derivation, Implementation,
  Engineering). They are rated independently, and Experiment is not a fifth dimension.
- **Only the dimensions relevant to a topic are targeted.** A tool-usage topic may target only
  Engineering; a derivation topic may target only Derivation. A topic does not need to span all
  four dimensions.
- The Evidence column names the kind of artifact that demonstrates the target. It feeds the
  Evidence column in PROGRESS.md; it is not a rating.
- Targets never change code permissions (AGENTS.md §3.6). Permission levels for implementation
  work are in AGENTS.md §4. In particular, Level 3 distributed implementations must run across
  multiple processes with correctness tests, and a production-grade FSDP is not an objective.

## 2. Matrix

### 2.3 Pretraining Data Engineering

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Text extraction (WARC / HTML → text / encoding) | Core | Theory Understood: failure modes. Engineering Understood: integrated into a pipeline. | Audit: own extraction vs WET |
| Language identification | Survey | Use fastText `lid.176`; understand what the threshold means. | Audit |
| PII masking | Core | Implementation Understood: own regexes. Engineering Understood. | Audit: false positives / negatives |
| Harmful-content filtering | Survey | Use Dolma fastText classifiers. | Audit |
| Gopher quality rules | Core | Implementation Understood. Theory Understood: why the rules are arbitrary. | Audit: rules vs own judgment |
| Quality classifier | Core | Theory + Implementation Understood: train one; precision / recall trade-off. | Controlled comparison |
| Exact line deduplication | Core | Implementation Understood: hash counting, two-pass rewrite. | Scale: throughput and memory |
| MinHash + LSH | Advanced | Derivation Mastered: Jaccard ≈ signature agreement, band/row candidate curve. Implementation Mastered: independent, validated against brute-force Jaccard. | Controlled + scale |
| Data mixing / synthetic data | Survey | Familiar. | — |
| Data quality → perplexity | Advanced | Engineering Mastered: design a controlled data ablation (fixed model and training, data is the only variable), attribute effects per filter, interpret results. | Controlled comparison |

### 2.2 LM Objective, Pre-training Practice, Scaling Laws, Evaluation

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Numerically stable softmax / cross-entropy / perplexity | Core | Derivation + Implementation Understood. | Unit test vs torch |
| AdamW | Core | Derivation + Implementation Understood: bias correction, decoupled weight decay. | Comparison vs `torch.optim.AdamW` |
| Cosine + warmup schedule, gradient clipping | Core | Implementation Understood. | Unit test |
| LR / batch-size tuning | Core | Engineering Understood: design a sweep, identify divergence. | Controlled comparison |
| Data loading / checkpointing / logging | Core | Implementation + Engineering Understood. | Unit test: resume equivalence |
| Decoding (temperature, top-p) | Core | Implementation Understood. | Unit test |
| Architecture ablation methodology | Core | Engineering Understood: single-variable ablations at matched parameters and compute. | Ablation |
| einsum / einops | Core | Implementation Understood. | — |
| Scaling laws | Advanced | Derivation Mastered: C ≈ 6ND, IsoFLOP profiles, power-law fit and extrapolation. Engineering Understood: experiment design within a budget. Prerequisites: §2.8.2 accounting, §2.8.1 hardware peaks and measurement. | Controlled comparison |
| LM evaluation (perplexity / benchmark fit / contamination) | Core | Theory + Engineering Understood. | — |

### 2.8.1 GPU Architecture and Performance

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Accelerator architecture | Core | Theory Understood: use it to explain a profile. | Analysis |
| Roofline / arithmetic intensity | Core | Theory + Derivation Understood. | Analysis |
| Benchmarking methodology | Advanced | Engineering Mastered: every measurement trap (asynchrony, warmup, variance) understood and avoided. | Scale profiling |
| Profiling tools (Nsight, NVTX, memory profiler) | Core | Engineering Understood. | — |

### 2.8.2 Training Optimization

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Resource accounting | Advanced | Derivation Mastered: derive FLOPs / memory / communication volume for a new architecture from scratch and reconcile with measurements. | Analysis: reconcile with measured memory and time |
| Mixed precision | Core | Theory + Derivation + Implementation + Engineering Understood. | Analysis: fp16 accumulation error. Comparison: bf16 vs fp32 training curves |
| Activation checkpointing | Core | Theory + Derivation Understood: complexity. Engineering Understood. | Analysis: memory vs recompute |
| Compilation and fusion | Core | Engineering Understood: use `torch.compile`, understand saved tensors. | — |
| Fused kernels | Survey | Familiar. | — |
| End-to-end training optimization | Advanced | Engineering Mastered: combine techniques under a compute budget, measure the gain, state the trade-offs. | Scale profiling |

### 2.8.3 GPU Kernels

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| CUDA / Triton basics | Core | Implementation Understood: simple kernels, block pointers. | Unit test |
| FlashAttention-2 | Advanced | Theory + Derivation + Implementation Mastered. Engineering Understood. | Comparison vs SDPA: numerics, speed, memory |
| Efficient attention variants | Survey | Familiar. | — |

### 2.8.4 Distributed Training

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Communication primitives and cost model | Advanced | Derivation Mastered: ring all-gather / reduce-scatter / all-reduce cost. Implementation: hand-written ring all-reduce (Level 3, multi-process, correctness-tested). | Scale: benchmark vs theory |
| DDP naive synchronization | Core | Implementation Understood: independent simplified synchronization (Level 3, multi-process, correctness-tested). | Unit test |
| DDP flat gradients / overlap / hooks | Core | Engineering Understood: communication share, overlap visible in a profile (Level 2). | Scale profiling |
| ZeRO-1 / pedagogical parameter sharding | Core | Implementation Understood: partition, local update, broadcast (Level 3, multi-process, correctness-tested). | Analysis: peak-memory breakdown |
| FSDP | Core | Engineering Understood: use FSDP2, analyze memory and prefetch (Level 2). Production-grade FSDP is not an objective. | Analysis |
| TP / PP / EP | Core | Theory + Derivation Understood (TP forward / backward). Implementation Familiar. | Analysis |
| Parallelism bottleneck analysis | Advanced | Derivation Mastered: communication-vs-compute inequalities for DP / FSDP / TP, 2D parallelism. | Analysis |
| Critical batch size | Survey | Familiar. | — |

### 2.8.5 Inference and Rollout

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| KV cache / PagedAttention / continuous batching | Core | Theory + Implementation Understood (KV cache). Engineering Understood. | Unit test |
| Speculative decoding / quantization | Survey | Familiar. | — |
| Rollout infrastructure (vLLM, weight sync) | Core | Engineering Understood. | — |

### 2.4 Reinforcement Learning (new entry)

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Off-policy PG and importance sampling (theory) | Advanced | Derivation Mastered: importance-weighted estimators; trajectory-level IS is unbiased with variance exponential in horizon; stepwise / token-level IS is biased (old-policy prefix and suffix) with reduced variance. Never described as unbiased. | Analysis |

### 2.5 LLM Post-training

| Topic | Tier | Target (relevant dimensions) | Evidence |
|---|---|---|---|
| Prompting | Core | Theory + Engineering Understood. | Comparison: prompt effect on RL dynamics |
| Rejection Fine-tuning / Expert Iteration | Core | Theory Understood: as a data-iteration paradigm. Implementation Understood. | Comparison |
| Feedback paradigms (RLHF / RLVR) | Core | Theory Understood: signal source, KL-regularized objective. | — |
| Preference data construction | Core | Engineering Understood. | — |
| Reward modeling | Core | Independent implementation (Level 3); Understood. | Unit test + comparison |
| Preference optimization (DPO family) | Core | Independent implementation (Level 3); Derivation + Implementation Understood. | Unit test + comparison |
| Verifiable rewards / graders | Core | Implementation + Engineering Understood. | Audit: parser errors |
| GRPO | Advanced | Theory + Derivation + Implementation Mastered. | Comparison: ≥ 4 seeds |
| Dr. GRPO | Advanced | Derivation Mastered: difficulty reweighting induced by removing std normalization. | Comparison |
| MaxRL | Advanced | Derivation Mastered: compute-indexed objective family, pass@k likelihood expansion, interpolation from expected-reward RL to maximum likelihood, the resulting policy-gradient estimator, and why it is an objective change rather than a normalizer change. | Comparison |
| Off-policy instantiations (PPO/GRPO clipping, CISPO, GSPO) | Advanced | Derivation + Implementation Mastered: surrogate objectives and bias–variance (IS theory referenced from §2.4). | Comparison: clip fraction |
| RL for LLMs pipeline engineering | Core | Implementation + Engineering Understood. | Unit test: normalization equivalence |
| Experimental rigor | Advanced | Engineering Mastered: seeds, variance, failed runs reported. | Throughout |
| Downstream evaluation | Core | Engineering Understood. | — |
| Safety alignment | Survey | Familiar. | — |
