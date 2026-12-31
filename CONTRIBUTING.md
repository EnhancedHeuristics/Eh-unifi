# Contributing to titanhold-unifi

## Adding Knowledge

1. Place deep reference notes in `knowledge/` (not duplicated inside `SKILL.md`).
2. Record the source URL (prefer `developer.ui.com`, official release notes, or live console OpenAPI specs) and verification date (`YYYY-MM-DD`).
3. Mark Early Access (`/ea`), unofficial legacy routes, and firmware-dependent behavior explicitly.
4. Scrub all hostnames, public IPs, MAC addresses, serial numbers, console IDs, emails, site names, and tokens before committing examples.

## Adding or Updating Skills

1. Create `skills/<kebab-case-name>/SKILL.md` with YAML frontmatter containing only `name` (matching the directory name) and a clear third-person `description` stating what the skill covers and when to activate it.
2. Keep `SKILL.md` concise; link out to `../../knowledge/...` and `../../scripts/...` using relative paths.
3. Ensure a human-accessible equivalent (script, snippet, or runbook) exists and record it in [knowledge/parity-matrix.md](./knowledge/parity-matrix.md).

## Adding or Updating Scripts

1. Reuse `src/unifiui/` (`UniFiClient`, config loading, redaction, pagination, and read-only guards).
2. Keep runtime dependencies at zero (Python 3.11+ stdlib) unless a dependency is clearly justified, vetted against GitHub Advisories, and documented.
3. Default every script to read-only operations and keep TLS verification enabled by default.
4. Support `--offline-fixture` where practical so scripts can be verified without live credentials.
5. Keep `scripts/snippets/powershell.ps1` compatible with Windows PowerShell 5.1 (no `&&`, no `??`, LF line endings via `.gitattributes`, BOM-free UTF-8).

## Verification Before Commit

```powershell
uv run --offline python -m unittest discover -s tests -v
```

## Multi-Language & CI Quality Standards

- **Python Offline Tooling (`src/`, `scripts/`, `tests/`):**
  - Keep `pyproject.toml` + `uv.lock` synchronized and run `uv run --offline python` (`compileall`, `unittest`, and Windows `cp1252` MCP stdio checks), while adopting `ruff` (`ruff check` + `ruff format --check`) and `mypy`.
- **POSIX Shell (`scripts/snippets/*.sh`, `containers/unifi-network/init-mongo.sh`):**
  - Check POSIX syntax with `sh -n` and `shellcheck -s sh`, and enforce deterministic formatting and LF endings with `shfmt -d`.
- **PowerShell 5.1 & 7.4 (`scripts/snippets/powershell.ps1`):**
  - Lint against [`PSScriptAnalyzerSettings.psd1`](./PSScriptAnalyzerSettings.psd1) (`5.1` and `7.4`) with `Invoke-ScriptAnalyzer -EnableExit` under both Windows PowerShell 5.1 and PowerShell 7.4 (`pwsh`), alongside parser and runtime security checks.
- **Docker Compose & Containers (`containers/`):**
  - Pin all container images to immutable `@sha256:` digests, enforce `no-new-privileges:true`, internal DB networks, and `127.0.0.1` loopback bindings, verify live TLS behavior via `container-smoke.yml`, and scan Compose/images with `trivy`.
- **GitHub Actions Security (`zizmor`):**
  - Pin workflow actions to full 40-char commit SHAs with `permissions: contents: read` and `persist-credentials: false`, retain CodeQL, and audit `.github/workflows/*.yml` with `zizmor`.
