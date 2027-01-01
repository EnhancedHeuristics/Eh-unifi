# Security Policy

## Reporting a Vulnerability

Please **do not** report security vulnerabilities through public GitHub issues, discussions, or pull requests.

1. **Primary Channel — GitHub Private Vulnerability Reporting:**
   Open the **Security** tab on `EnhancedHeuristics/Eh-unifi` and select **Report a vulnerability** to submit a private advisory directly to maintainers.
2. **Secondary Channel — Email:**
   If Private Vulnerability Reporting is unavailable, email **security@enhancedheuristics.ca** with:
   - Affected file, API surface, script, or commit SHA (64-character SHA-256)
   - Clear description of the issue and potential impact
   - Minimal synthetic/mock reproduction (`scripts/unifi_mock_server.py`) — never include live `UNIFI_API_KEY`, `UNIFI_LOCAL_API_KEY`, `UNIFI_ACCESS_TOKEN`, session cookies, `.unf` backups, MAC addresses, or console hostnames
3. **Direct Messaging:**
   Message **+1 (437) 332-1211** via **Signal** or **Telegram**.

## Security Boundaries & Response Expectations

- **Read-only by default & surface isolation:** `UniFiClient` blocks mutating HTTP verbs unless `--allow-writes` (or dual-lock MCP `UNIFI_MCP_ALLOW_WRITES=1` + `confirm_write=true`) is supplied, and isolates credentials per surface.
- **TLS & secret redaction:** TLS verification is enabled by default (`*.ui.com` unconditionally refuses disabled TLS checks), and sensitive response fields are redacted automatically.
- **Acknowledgement target:** Within **72 hours**.
- **Provenance:** This repository uses 64-character SHA-256 Git object IDs (`Git 2.41+`).
