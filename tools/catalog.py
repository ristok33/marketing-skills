"""Regenerate the portable skill inventory from the installed descriptions."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def inventory():
    skills = []
    for p in sorted((root / "skills").glob("*/SKILL.md")):
        header = p.read_text(encoding="utf8").split("---\n")[1]
        name = re.search("^name: (.*)$", header, re.MULTILINE)[1]
        if name != p.parent.name:
            raise ValueError(p)
        summary = json.loads(re.search("^description: (.*)$", header, re.MULTILINE)[1])
        skills.append(
            {
                "name": name,
                "version": "2.0.0",
                "path": f"skills/{name}",
                "summary": summary,
            }
        )
    return {"version": 1, "scaffolds": [], "plugins": [], "skills": skills}


if __name__ == "__main__":
    (root / "index.json").write_text(
        json.dumps(inventory(), indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
