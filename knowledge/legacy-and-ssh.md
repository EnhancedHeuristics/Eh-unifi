# Legacy Controller API & UniFi OS / Device SSH CLI

**Verified:** `2026-12-31` (community/vendor conventions; **unofficial** HTTP routes may change without notice).

Use these surfaces **only** when the official Site Manager, Cloud Connector, or `integration/v1` APIs do not expose the needed data or action.

---

## 1. Legacy / Unofficial UniFi OS Network API

On modern UniFi OS consoles (versions 4/5), applications sit behind the UniFi OS reverse proxy. Direct legacy port `8443` access is deprecated or restricted.

### Base Path

```http
https://{console-ip-or-fqdn}/proxy/network/api/s/{site_name}/...
```

(Default `{site_name}` is commonly `default`.)

### Authentication Flow (Cookie + CSRF)

1. `POST https://{console}/api/auth/login` with JSON body `{"username": "...", "password": "..."}`.
2. Store the returned session cookie (`TOKEN` or `UOS_TOKEN`) **and** capture the `X-CSRF-Token` response header.
3. For every subsequent state-changing request (`POST`/`PUT`/`PATCH`/`DELETE`), send both the session cookie and:
   ```http
   X-CSRF-Token: <token_value>
   ```
   Omitting `X-CSRF-Token` results in `400 Bad Request` or `401 Unauthorized`.

> **Caution:** Legacy sessions require a local admin account (do not use an interactive MFA cloud SSO login for automation). Do not commit cookies, passwords, or CSRF tokens. Prefer the official `X-API-Key` Integration API wherever possible.

---

## 2. UniFi OS Console SSH CLI (UDM, UCG, Cloud Key, UNVR)

Use SSH key authentication over a dedicated management VLAN whenever possible.

### Operator Key Generation & OpenSSH PQC Policy

Align operator SSH keys and client key-exchange (KEX) preferences with the Dec 30, 2026 USG/NIST post-quantum cryptography (PQC) and `>= P-384` transition baseline:

- **Operator Key Generation (`>= P-384`):** Generate `ecdsa-sha2-nistp521` (preferred) or `ecdsa-sha2-nistp384` operator keys:
  ```sh
  ssh-keygen -t ecdsa -b 521 -C "unifi-operator" -f ~/.ssh/id_ecdsa_unifi_p521
  ```
  Prefer `ecdsa-sha2-nistp521` and `ecdsa-sha2-nistp384` over legacy `ssh-ed25519`, `ecdsa-sha2-nistp256`, or `ssh-rsa` for new operator keys.
- **OpenSSH 9.9+ PQC KEX Priority:** Configure SSH clients to prioritize OpenSSH 9.9+ hybrid PQC `mlkem768x25519-sha256`, falling back to `sntrup761x25519-sha512` (or `sntrup761x25519-sha512@openssh.com` on OpenSSH 9.0–9.8), `ecdh-sha2-nistp521`, and `ecdh-sha2-nistp384`, while dropping standalone classical `curve25519-sha256` and `ecdh-sha2-nistp256` wherever the target console or device supports it:
  ```sshconfig
  # ~/.ssh/config (modern UniFi OS consoles on management VLAN)
  Host unifi-console-*.mgmt.internal
    IdentityFile ~/.ssh/id_ecdsa_unifi_p521
    IdentitiesOnly yes
    KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,ecdh-sha2-nistp521,ecdh-sha2-nistp384
    HostKeyAlgorithms ecdsa-sha2-nistp521,ecdsa-sha2-nistp384
    PubkeyAcceptedAlgorithms ecdsa-sha2-nistp521,ecdsa-sha2-nistp384
  ```
- **Legacy UniFi Hardware Compatibility Caveats:** Older APs, switches, and legacy gateways running embedded Dropbear or pre-UniFi OS 4.x builds frequently lack `mlkem768x25519-sha256`, `sntrup761x25519-sha512`, and `P-521`/`P-384` host keys, and may only negotiate `curve25519-sha256`, `ecdh-sha2-nistp256`, `ssh-ed25519`, `ecdsa-sha2-nistp256`, or legacy `ssh-rsa`. **Never** weaken `~/.ssh/config` globally (`Host *`); instead, isolate exceptions to explicit management-VLAN hosts or one-off adoption recovery commands:
  ```sh
  # Explicit host-scoped legacy fallback only when a legacy AP/switch rejects PQC/P-384+
  ssh -o KexAlgorithms=sntrup761x25519-sha512,ecdh-sha2-nistp521,ecdh-sha2-nistp384,curve25519-sha256,ecdh-sha2-nistp256 \
      -o HostKeyAlgorithms=+ssh-ed25519,ecdsa-sha2-nistp256 \
      admin@<legacy-device-ip>
  ```
  Wait for out-of-band MAC/IP verification before accepting or updating `known_hosts` entries after a factory reset or key rotation. If pre-UniFi OS 4.x Dropbear firmware also rejects `ecdsa-sha2-nistp521`/`ecdsa-sha2-nistp384` operator keys during initial adoption, fall back to local device credentials over the isolated management VLAN rather than issuing global `Ed25519`/`P-256` keys.

### Read-Only Diagnostic Commands

| Command | Purpose |
| --- | --- |
| `ubnt-device-info summary` | Hardware platform, firmware, and system vitals |
| `ubnt-systool cputemp` | Console CPU temperature |
| `ubnt-systool cpuload` | Console CPU load |
| `ubnt-systool portstatus` | Switch port link/diagnostic status |

---

## 3. Managed Device SSH CLI (APs, Switches, Legacy Gateways)

| Command | Risk | Purpose |
| --- | --- | --- |
| `info` | Read-only | Shows adoption state, firmware, MAC, and current Inform URL |
| `mca-cli` | Interactive | Drops into the UniFi management CLI interpreter |
| `mca-dump` | Read-only (sensitive output) | Dumps active JSON state/config held by the device agent — **scrub PSKs/keys before sharing** |
| `mca-top` / `mca-monitor` | Read-only | Legacy daemon/socket monitoring utilities |
| `set-inform http://<controller-ip>:8080/inform` | **State-changing** | Points an unadopted or moved device at a controller |
| `set-default` / `syswrapper.sh restore-default` | **DESTRUCTIVE** | Factory resets the device and wipes config |

### Safety Checklist for SSH Mutations

- Confirm exact target hostname, MAC address, IP, and console/site before running `set-inform`.
- Never run `set-default` or `syswrapper.sh restore-default` without explicit user approval and a verified recovery path (physical access or confirmed backup).
- Never paste raw `mca-dump` output into documentation or commits.
