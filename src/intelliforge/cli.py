import json
import sys
from pathlib import Path
from .core import generate_improvement_plan


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -m intelliforge.cli <request.json>")
    payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    result = generate_improvement_plan(
        payload.get("source"),
        payload.get("language", "unknown")
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
