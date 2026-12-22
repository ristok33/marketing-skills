"""Expose all skills inside this checkout without changing global agent settings."""

from pathlib import Path

root = Path(__file__).resolve().parents[1]
folder = root / ".agents" / "skills"
if __name__ == "__main__":
    folder.mkdir(parents=True, exist_ok=True)
    for skill in sorted((root / "skills").glob("*/SKILL.md")):
        target = folder / skill.parent.name
        if target.is_symlink() and target.resolve() == skill.parent:
            continue
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)
        target.symlink_to(
            Path("../../skills") / skill.parent.name, target_is_directory=True
        )
        print(target.name)
