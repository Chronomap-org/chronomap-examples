# Contributing to chronomap-examples

Same spirit as the main repo: small, scoped changes, and a working
example beats a clever one.

## Adding or changing an example

- It has to actually run: `python <example>/main.py` with no crashes,
  no external services, no API keys.
- Update `tests/test_examples_run.py` if you add a new example directory.
- Run `pytest tests/ -v` before opening a PR.
- If an example demonstrates a limitation or surprising behavior in
  ChronoMap itself (like `session_store/` does for TTL + `subscribe()`),
  say so in the example rather than working around it silently — the
  point is to show what actually happens, not an idealized version.

## Reporting a broken example

If an example's comments claim behavior that doesn't match what running
it actually does, that's a bug in the example (or in ChronoMap) — open
an issue here, or on the main [`Chronomap`](https://github.com/Chronomap-org/Chronomap)
repo if it's the library's behavior that's wrong.
