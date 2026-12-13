# Contributing to homelab-network-defense

Thank you for considering contributing! This project documents a defensive SOC lab environment with detection rules, playbooks, and infrastructure-as-code.

## Quick Start

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-improvement`
3. Make your changes
4. Run local validation (see below)
5. Submit a Pull Request

## Local Validation

Before submitting, please run:

```bash
# Markdown link check
npx markdown-link-check README.md docs/*.md --config .github/markdown-link-check-config.json

# Sigma rule validation (if yamllint available)
yamllint .github/workflows/ci.yml

# YARA syntax check
yara -w rules/yara/*.yar 2>/dev/null || true
```

## Pull Request Guidelines

- **One logical change per PR** — split large changes into multiple PRs
- **Descriptive title and description** — explain *what* and *why*
- **Update documentation** — if you change rules, configs, or add detections, update the relevant `.md` files
- **Evidence required** — for new detections or playbooks, include a screenshot in `images/` and update `CHECKLIST-PRINTS.md`
- **No secrets** — never commit API keys, tokens, or credentials

## Issue Templates

Use the appropriate template:
- **Bug Report** — broken rule, incorrect config, documentation error
- **Feature Request** — new detection, playbook, or guide
- **Documentation Improvement** — typo, clarification, missing section

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code.

## Security Issues

Do not file public issues for security vulnerabilities. See [SECURITY.md](SECURITY.md) for responsible disclosure.