# Cross-session handover

Portable Codex Skill for evidence-based continuity across coding sessions and agents.

## Install

Copy this directory into your Codex skills directory as `cross-session-handover`:

```text
<CODEX_HOME>/skills/cross-session-handover
```

The skill is then auto-discovered. No project-specific files or credentials are required.

## Initialize a project

```text
python scripts/init_handover.py /path/to/repository --project-name "Example"
```

The command creates only missing `HANDOVER.md`, `archive-index.md`, and `docs/decisions/README.md`; it refuses to overwrite existing files.

## Audit

```text
python scripts/check_handover.py /path/to/repository
```

The audit is read-only and reports duplicate indexes, orphaned records, hot-window overflow, broken references, and duplicate ADR numbers.

## Design principles

One current entry point, incremental handovers, append-only decisions, evidence-backed completion, explicit ownership, and no destructive workspace cleanup.
