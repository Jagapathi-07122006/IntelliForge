# IntelliForge

A deterministic first-pass code review planner for source text supplied by the user.

## Features
- Count non-empty lines and comment-like lines.
- Count function-like declarations and selected control-flow keywords.
- Produce heuristic review signals.
- Generate a prioritized human-review checklist.

## Input
```json
{
  "language": "python",
  "source": "def add(a, b):\n    return a + b\n"
}
```

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m intelliforge.cli examples/source.json
```

## Scope
Text-level heuristics only. IntelliForge does not execute code, run linters, prove security, or edit files.
