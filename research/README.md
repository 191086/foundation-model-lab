# Research

Papers, reading notes, derivations, and paper reproductions. One directory per
paper or research topic:

```text
research/
└── <paper-or-topic>/
    ├── notes.md          # reading notes: summary, working through the paper's math, questions
    ├── derivation.md     # optional: independent from-scratch derivation (Derivation evidence)
    └── reproduction/     # reproduction scripts and records, if any
```

`notes.md` and `derivation.md` differ by purpose, not by whether they contain
math. Notes record your understanding of the paper, including working through its
derivations step by step. `derivation.md` is your own reconstruction written
without referencing the paper; it is the evidence for the Derivation dimension in
`PROGRESS.md` (LEARNING.md §3.2), so it is kept separate to stay auditable. Create
it only when the derivation is itself a learning objective.

Runnable implementations live in `src/fml/`; experiment scripts and records
live in `experiments/`.
