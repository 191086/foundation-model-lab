# LEARNING.md

# Learning Protocol

## 1. Learning Philosophy

The purpose of learning is to develop independent problem-solving capabilities, not merely accumulate knowledge.

Every important topic should progress through five stages:

1. Conceptual Understanding
2. Mathematical Derivation
3. Independent Implementation
4. Experimental Validation
5. Technical Communication

AI can assist throughout the process, but the learner remains responsible for understanding and validating the results.

The cycle describes the full arc of a topic, not a mandatory starting point. The entry point is chosen per the adaptive protocol in AGENTS.md §3, based on the learner's assessed mastery in `PROGRESS.md`. A learner whose Derivation is already Mastered starts at Stage 3.

## 2. Learning Cycle

### Stage 1: Understand

- Identify the problem.
- Understand the motivation.
- Study the conceptual model.
- Understand the assumptions and limitations.

### Stage 2: Derive

- Derive important equations.
- Explain the meaning of every variable.
- Understand the relationship between equations.
- Identify mathematical assumptions.

### Stage 3: Implement

- Independently implement the core learning objective.
- Understand every important operation.
- Avoid copy-pasting reference implementations.
- Use AI only within the applicable assignment and project rules.

### Stage 4: Validate

- Run numerical tests.
- Check mathematical invariants.
- Compare against baselines.
- Investigate unexpected behavior.
- Analyze failure cases.

### Stage 5: Explain

The learner should be able to:

- Explain the algorithm without reading notes.
- Derive its key equations.
- Explain why it works.
- Explain when it fails.
- Compare it with alternative approaches.
- Describe its practical applications.

## 3. Mastery Criteria

A topic is not considered mastered merely because its implementation works.

A topic is considered mastered when the learner can independently:

- Explain the underlying problem.
- Derive the key mathematical formulation.
- Implement the core mechanism.
- Debug common failures.
- Validate the implementation.
- Explain computational trade-offs.
- Apply the knowledge to a new problem.

### 3.1 Four Mastery Levels

Each topic is rated separately on four dimensions: Theory, Derivation,
Implementation, and Engineering. The dimensions are never merged into one score.

| Level | Theory | Derivation | Implementation | Engineering |
|---|---|---|---|---|
| Unfamiliar | Cannot state the problem the method solves. | Cannot state the key equations. | Has never written it. | No hands-on experience. |
| Familiar | Can summarize the idea and when it is used; assumptions and limits are unclear. | Can follow a derivation with notes; cannot reproduce it unaided. | Has read a reference implementation; can modify it but not write it from scratch. | Has used a library or tool that wraps it, without having debugged it. |
| Understood | Can explain the mechanism, assumptions, and failure modes unaided. | Can reproduce the key derivations unaided and define every variable. | Has implemented it independently; passes numerical and invariant tests. | Has integrated it into a real pipeline and debugged common failures. |
| Mastered | Can compare alternatives, transfer it to a new problem, and identify open issues. | Can extend or adapt the derivation to a new setting. | Implementation validated against baselines; can design the tests that would catch its own bugs. | Has profiled and optimized it in realistic settings and made explicit trade-offs. |

`—` means not assessed. It is not Unfamiliar, and no inference may be drawn from it.

### 3.2 Evidence Requirement

A level is assigned per dimension only with evidence: derivation notes, a
validated implementation, an experiment record, or a documented diagnostic
exchange (AGENTS.md §3.5). Completing a lesson never raises a level. Mastery in
one dimension says nothing about the others.

## 4. Experiment Records

For each substantial experiment, record:

- Objective
- Hypothesis
- Theoretical background
- Implementation
- AI assistance used
- Configuration
- Results
- Failure analysis
- Conclusions
- Remaining questions

Experiments that change a mastery rating are also indexed in `PROGRESS.md`.

## 5. AI Usage Reflection

After completing a substantial learning task, answer:

1. What did I understand independently?
2. What did AI help me understand?
3. Which decisions did I make myself?
4. Can I explain the implementation without AI?
5. Can I reproduce the result independently?
6. What did I learn that can transfer to another problem?

## 6. Progress Measurement

Measure progress by demonstrated capabilities, not time spent or number of topics completed.

Prefer:

- Independent derivations.
- Correct implementations.
- Reproducible experiments.
- Meaningful technical explanations.
- Successful debugging.
- Research reproduction.
- Upstream open-source contributions.

Progress is recorded in `PROGRESS.md` per topic and per dimension (Section 3), never as a single completion percentage.