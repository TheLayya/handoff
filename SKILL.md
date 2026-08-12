---
name: cross-session-handover
description: Generic, evidence-based continuity for coding projects across sessions and agents. Use when onboarding a repository, resuming work, recording handovers, preserving decisions, auditing workspace drift, or preparing a project for another agent.
---

# Cross-session handover

Apply this protocol to any repository. Never copy transcripts as the source of truth.

## Start

1. Find the repository root. Read its agent instructions if present.
2. Read `docs/HANDOVER.md` when it exists, then only the latest relevant handover and referenced ADRs.
3. Run `git status --short` and inspect overlapping diffs before planning or editing.
4. Classify your role: proposal, supervisory review, implementation, or verification. Keep review and implementation separate.
5. If continuity files do not exist, offer initialization with `scripts/init_handover.py`; never create a competing current-state file beside an existing `HANDOVER.md`.

## Canonical model

- `docs/HANDOVER.md` is the single current entry point.
- `docs/handover/NN-topic.md` stores incremental, evidence-backed session records.
- `docs/handover/archive-index.md` is the cold index; rotate links, do not move files by default.
- `docs/decisions/ADR-NNN-topic.md` stores append-only design decisions. Supersede accepted ADRs with new ADRs; do not rewrite them.
- Tool-specific orchestration state stays in that tool, not in repository claims.

## Safety and evidence

Never reset, clean, checkout, overwrite, or bulk-stage existing work without explicit authorization. Use explicit file lists and one writer per file. Inspect untracked artifacts before staging. A completion claim must include exact commands and results; otherwise use `pending` or `blocked`.

## End

Create a numbered handover only for new facts. Update one hot index atomically, keeping roughly 10–15 entries; rotate older links to the cold index. Use:

```text
ROLE: proposal | supervisory-review | implementation | verification
STATUS: completed | blocked | pending
SCOPE: inspected/changed files and behavior
RESULT: evidence-backed outcome
FILES: changed files, or none
VERIFICATION: exact commands and key results
RISKS: unresolved assumptions or external blockers
NEXT: one explicit next action
DO_NOT_REPEAT: invalidated approaches and safety constraints
```

## Utilities

From this skill directory:

```text
python scripts/init_handover.py <repo-root> [--project-name NAME]
python scripts/check_handover.py <repo-root>
```

Both utilities are non-destructive unless `init_handover.py` is explicitly run; initialization refuses to overwrite existing files.
