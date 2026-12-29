# Experiments

Experiment scripts, configurations, and records. Create one directory per topic or
experiment rather than a flat dump of scripts:

```text
experiments/
└── <topic>/
    ├── README.md      # experiment record (fields listed in LEARNING.md §4)
    ├── <name>.py      # runnable script
    └── configs/       # explicit configuration, if any
```

Run scripts through the project environment so the `fml` package resolves:

```bash
uv run python experiments/<topic>/<name>.py
```

Large artifacts (checkpoints, logs, datasets) must not be committed. They are
excluded by the root `.gitignore`.
