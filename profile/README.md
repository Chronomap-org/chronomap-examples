# Chronomap

Tools for working with time-versioned data in Python.

| Repo | What it is | Status |
|---|---|---|
| [`Chronomap`](https://github.com/Chronomap-org/Chronomap) | The core library — a thread-safe, time-versioned key-value store. | Active. 246 tests, 100% coverage, CI green on every push. |
| [`chronomap-examples`](https://github.com/Chronomap-org/chronomap-examples) | Five runnable examples (config store, sessions, metrics, audit log, game state). | Active. Installs from `Chronomap`'s `main` branch until the core is published to PyPI. |
| `chronomap-benchmarks` | Reproducible performance numbers, replacing README claims with something you can run yourself. | Not started yet. |

## Getting started

```bash
pip install git+https://github.com/Chronomap-org/Chronomap.git
```

(A real PyPI release is on the roadmap — check `Chronomap`'s README for
the current install instructions, since this may be out of date by the
time you read it.)

## Contributing

Each repo has its own `CONTRIBUTING.md` with specifics, but the shared
expectations across all of them:

- A PR without a test for the behavior it changes is a PR that's hard
  to review — add one.
- Small, scoped changes over big ones. Two PRs that each do one thing
  beat one PR that does two.
- CI has to be green. If it's red, that's the first thing to fix, not
  something to explain around.

Issue templates, the PR template, and the security policy in this
`.github` repo apply org-wide unless a specific repo overrides them.

No pressure, no roadmap theater — this is a small project maintained in
spare time. Issues and PRs are read and responded to, just not always
quickly.
