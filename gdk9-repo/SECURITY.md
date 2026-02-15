# Security Policy

## Supported scope

Security reports are accepted for:

- `gdk9_pipeline.py`
- `gdk9_program.py`
- `telegram_gdk9_bot.py`

## Reporting a vulnerability

Please report vulnerabilities privately to the project maintainer before public disclosure.

Recommended report content:

- Affected file and function
- Reproduction steps
- Impact assessment
- Suggested remediation

## Hardening notes

- Keep `TELEGRAM_BOT_TOKEN` in environment variables only
- Do not commit runtime state files containing user metadata
- Run dependency and static checks before release

## Disclosure process

- Acknowledge report receipt
- Validate and triage impact
- Prepare patch and release notes
- Publicly disclose after mitigation is available
