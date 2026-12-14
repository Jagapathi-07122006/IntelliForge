import re

FUNCTION_PATTERNS = {
    "python": re.compile(r"^\\s*def\\s+[A-Za-z_][A-Za-z0-9_]*\\s*\\(", re.MULTILINE),
    "javascript": re.compile(r"\\bfunction\\s+[A-Za-z_$][A-Za-z0-9_$]*\\s*\\("),
    "java": re.compile(r"\\b(public|private|protected)?\\s*(static\\s+)?[\\w<>\\[\\]]+\\s+[A-Za-z_][A-Za-z0-9_]*\\s*\\([^;]*\\)\\s*\\{"),
}
CONTROL_PATTERN = re.compile(r"\\b(if|for|while|try|except|catch|switch|case)\\b")
COMMENT_PREFIXES = ("#", "//", "/*", "*", "--")


def inspect_source(source, language="unknown"):
    if not isinstance(source, str):
        raise TypeError("source must be a string")
    if not source.strip():
        raise ValueError("source must not be empty")
    normalized = language.lower().strip() if isinstance(language, str) else "unknown"
    lines = source.splitlines()
    nonempty = [line for line in lines if line.strip()]
    comment_like = [
        line for line in nonempty
        if line.lstrip().startswith(COMMENT_PREFIXES)
    ]
    pattern = FUNCTION_PATTERNS.get(normalized)
    function_count = len(pattern.findall(source)) if pattern else None
    return {
        "language": normalized,
        "total_lines": len(lines),
        "nonempty_lines": len(nonempty),
        "comment_like_lines": len(comment_like),
        "function_like_count": function_count,
        "control_keyword_count": len(CONTROL_PATTERN.findall(source)),
        "function_count_note": (
            "Regex estimate; not a full syntax parse."
            if pattern else "No language-specific function pattern selected."
        ),
    }


def assess_quality(metrics):
    findings = []
    if metrics["nonempty_lines"] > 200:
        findings.append({
            "signal": "large_source_block",
            "severity": "review",
            "message": "Review whether this source block contains multiple responsibilities."
        })
    if metrics["function_like_count"] is not None and metrics["function_like_count"] == 0:
        findings.append({
            "signal": "no_function_declarations_detected",
            "severity": "informational",
            "message": "No function-like declarations were detected by the selected pattern."
        })
    if metrics["control_keyword_count"] > 20:
        findings.append({
            "signal": "many_control_keywords",
            "severity": "review",
            "message": "Review control flow for readability and opportunities to simplify."
        })
    if metrics["nonempty_lines"] and metrics["comment_like_lines"] == 0:
        findings.append({
            "signal": "no_comment_like_lines",
            "severity": "informational",
            "message": "Consider whether important non-obvious decisions need explanation."
        })
    return {
        "finding_count": len(findings),
        "findings": findings,
        "note": "Heuristic signals only; they are not proof of bugs or security issues."
    }


def generate_improvement_plan(source, language="unknown"):
    metrics = inspect_source(source, language)
    assessment = assess_quality(metrics)
    actions = [
        "Confirm the intended behavior and requirements with the code owner.",
        "Review each heuristic signal in the context of the full project.",
        "Run the project's approved formatter, linter, and tests separately.",
        "Record verified changes and test results after human review."
    ]
    return {
        "metrics": metrics,
        "assessment": assessment,
        "improvement_plan": actions,
        "limitations": [
            "The source is inspected as text; it is not executed.",
            "Regex metrics are approximate and may misclassify syntax.",
            "No finding or absence of findings proves correctness or security."
        ]
    }
