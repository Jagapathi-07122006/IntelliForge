# Explainability

## Decision / Reasoning
IntelliForge performs deterministic text-level inspection of source code supplied as a string. It counts non-empty lines, comment-like lines using simple language-neutral prefixes, function-like declarations using a regular expression, and occurrences of selected complexity-related keywords such as `if`, `for`, `while`, `try`, and `except`.

The tool then emits heuristic review signals. For example, a high line count may suggest reviewing whether a function or file has too many responsibilities. Repeated complexity keywords may suggest checking control flow. These are prompts for human review, not proof of a defect. The analyzer does not parse an abstract syntax tree and does not understand language semantics.

## Inputs / Data sources
The only data source is source text supplied directly by the caller, plus a caller-provided language label. The prototype recognizes a small set of language labels for reporting purposes but uses generic text heuristics. It does not read local files, clone repositories, inspect package manifests, or query external services.

## Implementation
- `src/intelliforge/core.py` validates input, calculates text-level metrics, produces heuristic findings, and builds an improvement checklist.
- `src/intelliforge/cli.py` reads a JSON request file and prints a JSON report.
- `tests/test_core.py` covers metrics, empty input, findings, and plan generation.
- `tools/*.yaml` describe source inspection, quality assessment, and improvement planning.
- `skills/evidence-based-code-review/SKILL.md` documents the intended review workflow.

## Limits / Known issues
IntelliForge is a deterministic local prototype. It does not execute code, parse full language grammars, run linters, detect all bugs, prove security, measure runtime performance, or modify source files. Regex-based counts may miss valid syntax or count keywords inside strings and comments. Findings require human review and project context before action.
