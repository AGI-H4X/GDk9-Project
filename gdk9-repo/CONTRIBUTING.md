# Contributing

## Scope

This repository contains a symbolic reasoning reference implementation centered on prioritization and resource allocation mechanics.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
```

No third-party dependencies are required for the core scripts.

## Development checks

```bash
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m py_compile gdk9_pipeline.py gdk9_program.py telegram_gdk9_bot.py
```

## Style guidelines

- Keep modules readable and typed where practical
- Preserve deterministic outputs for testability
- Add tests for behavior changes in the pipeline or kernel
- Do not commit secrets or local state files

## Pull request expectations

- Clear summary of change and rationale
- Tests added or updated when behavior changes
- Backward-compatibility note for CLI changes
