from __future__ import annotations

import re
import sys
from pathlib import Path


def main(root: str) -> int:
    base = Path(root)
    handover = base / "docs" / "HANDOVER.md"
    directory = base / "docs" / "handover"
    errors: list[str] = []
    if not handover.exists():
        errors.append("missing docs/HANDOVER.md")
    if not directory.exists():
        errors.append("missing docs/handover/")
    if errors:
        print("ERROR: " + "; ".join(errors))
        return 2
    text = handover.read_text(encoding="utf-8", errors="replace")
    headings = re.findall(r"^#{1,3} .*?(?:Recent handovers|最近交接)[^\n]*$", text, re.M | re.I)
    if len(headings) > 1:
        errors.append(f"multiple recent-handover sections ({len(headings)})")
    archive = directory / "archive-index.md"
    archive_text = archive.read_text(encoding="utf-8", errors="replace") if archive.exists() else ""
    hot_links = set(re.findall(r"handover/(\d{2,})-[^)]*\.md", text))
    all_links = hot_links | set(re.findall(r"(?:handover/)?(\d{2,})-[^)]*\.md", archive_text))
    files = {p.stem.split("-", 1)[0] for p in directory.glob("[0-9][0-9]-*.md")}
    orphaned = sorted(files - all_links, key=int)
    if orphaned:
        errors.append("orphaned numbered handovers: " + ", ".join(orphaned))
    if len(hot_links) > 15:
        errors.append(f"hot index has {len(hot_links)} entries (target <= 15)")
    decisions = base / "docs" / "decisions"
    if decisions.exists():
        nums = [int(m.group(1)) for p in decisions.glob("ADR-*.md") if (m := re.match(r"ADR-(\d+)-", p.name))]
        if len(nums) != len(set(nums)):
            errors.append("duplicate ADR numbers")
    if errors:
        print("WARN:\n" + "\n".join(f"- {item}" for item in errors))
        return 1
    print("OK: continuity structure is internally consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
