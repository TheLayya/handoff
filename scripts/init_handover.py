from __future__ import annotations
import argparse
from pathlib import Path

HANDOVER = """# Project handover index\n\nThis is the single current entry point. Read only the latest relevant handover.\n\n## Current status\n\n- Project: {name}\n- Status: initialize and verify\n\n## Recent handovers\n\n| File | Summary |\n| --- | --- |\n\n## Next step\n\nRun the repository's tests and record the baseline in the first numbered handover.\n"""
ARCHIVE = "# Handover archive index\n\nCold index of older handover records. Files remain in `docs/handover/`.\n"
DECISIONS = "# Architecture decision records\n\nUse append-only `ADR-NNN-title.md` files. Accepted records are superseded, never rewritten.\n"

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("repo_root")
    p.add_argument("--project-name", default="Unnamed project")
    a = p.parse_args()
    root = Path(a.repo_root).resolve()
    files = {root/"docs"/"HANDOVER.md": HANDOVER.format(name=a.project_name), root/"docs"/"handover"/"archive-index.md": ARCHIVE, root/"docs"/"decisions"/"README.md": DECISIONS}
    for path, content in files.items():
        if path.exists():
            print(f"refusing to overwrite: {path}")
            return 2
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"created {path}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
