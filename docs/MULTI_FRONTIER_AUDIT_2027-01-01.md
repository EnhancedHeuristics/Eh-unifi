# Multi-Frontier Public-Readiness Audit — `Eh-unifi`

| Field | Value |
| :--- | :--- |
| **Repository** | `EnhancedHeuristics/Eh-unifi` (+ `Eh-unifi.wiki`) |
| **Visibility** | Public (`MIT` License) |
| **Audit & Remediation Date** | `2027-01-01` |
| **Baseline SHA-256 OID** | `c0980907f5b44d497becc3257a37dc7b7705208a873064b0abc1d1f332d9376b` (wiki: `b5b11ae210edcea5d38597736f764acf91ed0ec641adbb28fede69adea5b4862`) |
| **Git Object Format** | `sha256` (64-character OIDs, `core.autocrlf = false`) |
| **Participating Audit Streams** | `stream-carbon` (Security/CI/Crypto), `stream-neon` (Architecture/Tests/Validators), `stream-hydrogen` (Visibility/Docs/Wiki/Branding), `stream-helium` (Hygiene/Legal/Licensing) |

---

## 1. Per-Model Findings & Disposition

### 1.1 `stream-carbon` (Security, Hardening, Org Segregation, CI/Workflow & Crypto)

| ID | Sev | Citation | Finding Summary | Status | Resolution / Rationale |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `CARBON-UNIFI-01` | P1 | `SECURITY.md` (repo root) | Missing repository-root `SECURITY.md` disclosure policy. | **FIXED** | Added `SECURITY.md` matching `.github/SECURITY.md` (`security@enhancedheuristics.ca`, GitHub PVR, surface credential isolation & TLS boundaries) and asserted in `tests/test_repo_structure.py`. |
| `CARBON-UNIFI-02` | P2 | `src/unifiui/client.py:394-403` | `_build_urllib_transport` omitted explicit `ssl_ctx.minimum_version = ssl.TLSVersion.TLSv1_2`. | **FIXED** | Set `ssl_ctx.minimum_version = ssl.TLSVersion.TLSv1_2` in `_build_urllib_transport` (`src/unifiui/client.py:406`). |
| `CARBON-UNIFI-03` | P2 | `.github/dependabot.yml`, `containers/*/docker-compose.yml`, `.github/workflows/ci.yml` | Missing `docker-compose` Dependabot entries, container resource limits (`pids_limit`, `mem_limit`), and `-W error::ResourceWarning` / `python -O` / `ruff` in CI. | **FIXED / DEFERRED (ruff, cap_drop)** | Added `docker-compose` Dependabot entries for `/containers/unifi-network` & `/containers/unifi-os-server`, `pids_limit`/`mem_limit` to `unifi-network` and `mem_limit` to `unifi-os-server`, and `-W error::ResourceWarning` + `python -O` to `ci.yml`. `cap_drop: [ALL]` on LinuxServer `s6-overlay` / `unifi-os-server` systemd images and `ruff check` deferred until live container soak / org template update. |
| `CARBON-UNIFI-04` | P3 | `tests/test_repo_structure.py`, `wikis/Eh-unifi.wiki/_Footer.md:1` | Missing cross-org & protected-title assertions; wiki footer showed `titanhold.ca`. | **FIXED** | Added `_TITANHOLD_RE` & `_PROTECTED_TITLE_RE` checks to `tests/test_repo_structure.py` and fixed `wikis/Eh-unifi.wiki/_Footer.md:1` to `enhancedheuristics.ca`. |

### 1.2 `stream-neon` (Architecture, Code Quality, Tests, Validators & Cross-Repo Contracts)

| ID | Sev | Citation | Finding Summary | Status | Resolution / Rationale |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `NEON-UNIFI-01` | P2 | `mcp_config.example.json:3`, `src/unifiui/mcp_server.py:48`, `tests/test_mcp_server.py:69`, `tools/validate_repo.py` | Legacy MCP key `"unifi-ui-mcp"` mismatched `plugin.json["name"]` (`"eh-unifi"`); missing standalone `tools/validate_repo.py`. | **FIXED** | Renamed `"unifi-ui-mcp"` -> `"eh-unifi"` across `mcp_config.example.json`, `src/unifiui/mcp_server.py`, and `tests/test_mcp_server.py`; added thin `tools/validate_repo.py` CLI wrapper. |
| `NEON-UNIFI-02` | P3 | `tests/test_repo_structure.py`, `tests/test_mock_lab_e2e.py` | 3 POSIX `sh`/MSYS unit tests skip on Windows and rely on `ubuntu-latest` CI. | **VERIFIED CLEAN** | `test-unix` (`ubuntu-latest`) and `test-windows-ps51` (`windows-latest`) both run in `.github/workflows/ci.yml`. |

### 1.3 `stream-hydrogen` (Public Visibility, Documentation, Onboarding, Branding & Wiki Parity)

| ID | Sev | Citation | Finding Summary | Status | Resolution / Rationale |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `HYDRO-UNIFI-01` | P1 | `SECURITY.md` (repo root), `README.md` | Missing root `SECURITY.md` and missing security link in `README.md`. | **FIXED** | Added `SECURITY.md` and `## Security` section in `README.md`. |
| `HYDRO-UNIFI-02` | P2 | `README.md:1-152` | Omitted dark/light wordmark header, `## License` section, and `THIRD_PARTY_NOTICES.md` link. | **FIXED** | Added `<picture>` dark/light wordmark header, Windows `%USERPROFILE%` plugin path, and `## License` linking `LICENSE` and `THIRD_PARTY_NOTICES.md`. |
| `HYDRO-UNIFI-03` | P2 | `README.md:99-135` | Quickstart omitted mock server, validator CLI, and container verify commands. | **FIXED** | Added `tools/validate_repo.py`, `scripts/unifi_mock_server.py --help`, and `scripts/unifi_container_verify.py --help` to `README.md` Quickstart. |
| `HYDRO-UNIFI-04` | P1/P2 | `wikis/Eh-unifi.wiki/Home.md:1,7`, `_Sidebar.md:1,17-18`, `_Footer.md:1` | Title used `EnhancedHeuristics UniFi` instead of `Eh-unifi`; broken `#projects` anchor; stale `[titanhold.ca]` footer text. | **FIXED** | Standardized titles to `Eh-unifi` / `Eh-unifi Wiki`, fixed `#projects` -> `#eh-suite`, updated `_Footer.md` to `[enhancedheuristics.ca](https://enhancedheuristics.ca)`, and linked `Eh-unifi/blob/main/SECURITY.md`. |
| `HYDRO-UNIFI-05` | P3 | `CODE_OF_CONDUCT.md` | Missing at repo root. | **DEFERRED** | Covered organization-wide by `.github/CODE_OF_CONDUCT.md`. |

### 1.4 `stream-helium` (File Hygiene, Legal, Attribution & Release Readiness)

| ID | Sev | Citation | Finding Summary | Status | Resolution / Rationale |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `HELIUM-UNIFI-01` | P1 | `SECURITY.md` (repo root) | Missing root `SECURITY.md`. | **FIXED** | Added `SECURITY.md`. |
| `HELIUM-UNIFI-02` | P2 | `LICENSE:3` | Copyright year read `2026`. | **FIXED** | Updated `LICENSE:3` and `README.md` to `2026-2027 Andrew D. Paolucci / EnhancedHeuristics.ca`. |
| `HELIUM-UNIFI-03` | P3 | `THIRD_PARTY_NOTICES.md:1-8` | Brief 8-line notices file. | **VERIFIED CLEAN** | Zero external runtime/bundled packages (`uv.lock` resolves 1 package: `eh-unifi`); Ubiquiti/UniFi trademark attribution is explicitly stated. |

---

## 2. Post-Edit Verification Results

Executed on Windows 11 (`PowerShell 5.1`) after code and doc edits:

```text
> & $py tools\validate_repo.py
VALIDATE_REPO_OK (9 structure checks passed) (exit 0)

> & $py -W error::ResourceWarning -O -m unittest discover -s tests -v
Ran 77 tests in 7.046s — OK (skipped=3: POSIX sh/MSYS checks verified in ubuntu-latest CI) (exit 0)

> uv lock --check --offline
Resolved 1 package in 0.65ms (exit 0)
```

---

## 3. Public-Visibility Readiness Rubric

| Criterion | Status | Evidence |
| :--- | :---: | :--- |
| Root governance (`README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`) | **PASS** | All 5 files present; `SECURITY.md` enforced by `tests/test_repo_structure.py` |
| MCP & plugin contract consistency (`eh-unifi`) | **PASS** | `plugin.json`, `mcp_config.example.json`, `mcp_server.py`, and `test_mcp_server.py` aligned |
| TLS `>= 1.2` floor, Compose bounds & Python `-O` suite | **PASS** | `src/unifiui/client.py:406`, `containers/*/docker-compose.yml`, `77` tests pass |
| Companion wiki (`Eh-unifi.wiki`) parity & zero `TitanHold` leaks | **PASS** | Title, `_Footer.md`, `Home.md`, `_Sidebar.md` updated and committed |
