# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.x.x   | :white_check_mark: |

## Reporting a Vulnerability

This project documents defensive security configurations and detection rules. It does not contain application code with vulnerabilities. However, if you discover:

1. **Secrets accidentally committed** (API keys, tokens, credentials) — report immediately via GitHub Security Advisory (private)
2. **Insecure default configurations** in the documented guides — open a regular issue or PR with the fix
3. **Detection rule bypasses** — open an issue with details and suggested improvement

### Private Disclosure

For sensitive findings (exposed secrets in repo history), use GitHub's **Security Advisory** feature:
- Go to Security tab → Report a vulnerability
- This creates a private draft for maintainers

### Public Issues

For configuration improvements, rule enhancements, or documentation fixes, use the standard issue templates.

## Scope

This policy covers:
- All files in this repository
- Configuration examples (pfSense, Wazuh, Suricata, Sysmon, Sigma, YARA)
- Playbooks and runbooks
- Infrastructure-as-Code (Terraform, Ansible)

## Out of Scope

- Third-party tools referenced (pfSense, Wazuh, Elastic, etc.) — report to their maintainers
- Lab environment setup — this is documentation for your own isolated lab