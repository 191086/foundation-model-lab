# Research

Papers, reading notes, derivations, and paper reproductions, plus the knowledge
notes written once a knowledge point is completed. One directory per paper or
research topic, and one note per knowledge point under `notes/`:

```text
research/
├── notes/
│   └── <area>/           # research area from README Section 2, kebab-case
│       └── <topic>.md    # knowledge note for one knowledge point (AGENTS.md §3.8)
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

## Knowledge Notes

A knowledge note (`notes/<area>/<topic>.md`) records the interaction between the
agent and the learner across the learning, practice, or review of a knowledge
point (AGENTS.md §3.8). The note is written once the knowledge point is
completed; it is not maintained incrementally during the session. The learner's
answers and derivations are recorded faithfully and tagged, because they are the
evidence cited in `PROGRESS.md`. A knowledge note is organized by area rather
than by paper because a knowledge point is usually built from several sources and
sessions; it cites the reading notes under `<paper-or-topic>/`.

Note language is customizable. Default, as in `PROGRESS.md`: headings are
English; content is written in the learner's language; technical terms and math
stay in English. A global default may be recorded in `profile/learner-profile.md`
§5 as `Note language:`; a single note overrides it with a `Language:` field in
its meta block; with neither set, the default applies. Field values: `zh` —
headings and content in Chinese, technical terms and math in English; `en` —
fully in English; any other value is read as a plain description of the intended
mix. Tag items as `[learner]` (said or written by the learner), `[agent]`
(explained by the agent), or `[unresolved]`. For a Level 3 objective the note
holds no solution code or implementation-equivalent pseudocode (AGENTS.md §4–6).
Math in notes follows `../docs/notation.md`; when a source uses a different
notation, translate it and record the mapping (AGENTS.md §12).

```markdown
# <Topic>

- Area: <research area>
- Prerequisites: <topics relied on, with their PROGRESS.md levels>
- PROGRESS.md row: <Area | Topic>
- Status: <what is done, what is next>
- Language: <optional: zh / en / free text; omit for the default>

## 1. Problem and Motivation
## 2. Key Concepts
## 3. Derivations
## 4. Diagnostics
## 5. Implementation Notes
## 6. Pitfalls and Failure Modes
## 7. Open Questions
## 8. References

## Session Log

### YYYY-MM-DD — <what was done> — <dimensions exercised> — PROGRESS.md Session N
```

Sections 1–2 hold Theory; section 3 one subsection per result, each tagged;
section 4 each diagnostic question with the learner's answer and an assessment;
section 5 design decisions, tensor shapes, validation criteria, and paths into
the learner's code; section 8 papers, documentation, and code paths. Revise the
top sections as understanding deepens and append to the Session Log; past
session entries are not rewritten.
