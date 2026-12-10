# ORCA + T27 Transfer Package

This package contains all the configuration, skills, and work needed to transfer ORCA + T27 setup to another machine. Now with **`.t27` source-of-truth hardening**.

## Contents

```
/ORCA_TRANSFER/
  skills/           - All composed/relevant skills
  profiles/         - DSH profile configuration
  specs/            - Panel spec files
  hardening/        - doctor/verify/update/secrets-guard/versioning/cache specs
  logic/            - Source-of-truth .t27 specs (orchestrator, Pareto, GODMODE)
  configs/          - Additional configuration
  docs/             - Diagnosis and reports
  TRANSFER_README.md - This file
```

## Key Files

### 1. DSH Profile Configuration (`profiles/`)
- `dsh-profile-web.json` — Live web profile with `@local/t27-gateway` translated to `github:gHashTag/t27-gateway-panel` (git spec, not link:)
- `cordis.patch.yml` — Patch layer for model routing, provider selection, and t27-gateway enablement

### 2. Composed Skills (`skills/`)
- `godmode-existing.SKILL.md` — GODMODE orchestrator composed from 11 existing skill families
- `economy-work-mode.SKILL.md` — Cheapest path first, free model default policy
- `pane-first.SKILL.md` — T27 OS pane delivery, PTY auto-submit, slot watchdog
- `claim-guard.SKILL.md` — Ternary format claim rules & suppression (2026-08-09)
- `claim-seams.SKILL.md` — 6 ways a true measurement becomes a false sentence

### 3. Panel Specification (`specs/`)
- `gateway_ui.t27` — Panel layout law with toolbar wrap, long-text wrap, overflow settings (39/39 tests pass on fresh clone)
- `client.js` — Client logic reading generated values from spec

### 4. Hardening Specs (`hardening/`) — **NEW**
ORCA_TRANSFER_HARDENING_V1: doctor, verify, update, secrets-guard, versioning, cache

### 5. Source-of-Truth Logic (`logic/`) — **NEW**
T27_LOGIC_SOURCE_OF_TRUTH_V1: orchestrator, Pareto priority, GODMODE broadcast, setup

### 6. Diagnosis and Reports (`docs/`)
- `gateway-panel-diagnosis.md` — Full layout + ORCA diagnosis

## Hardening (ORCA_TRANSFER_HARDENING_V1)

### Pareto-Ordered Checks (most to least critical):

| # | Spec | Purpose | Status |
|---|------|---------|--------|
| 1 | `doctor.t27` | Environment doctor — Node, DSH, profile, panel, GODMODE components | ✅ Created |
| 2 | `verify.t27` | Integrity verifier — file hashes, structure, skill files | ✅ Created |
| 3 | `update.t27` | Update mechanism — check for updates, apply, rollback | ✅ Created |
| 4 | `secrets-guard.t27` | Secrets guardian — never commit secrets, gitleaks enforcement | ✅ Created |
| 5 | `CI` | GitHub Actions — auto-tests on every push (workflow in .github/) | ⚠️ Configure next |
| 6 | `versioning.t27` | Semver 2.0.0 + changelog — MAJOR/MINOR/PATCH with owner GO | ✅ Created |
| 7 | `rollback` | Rollback mechanism — restore to PREVIOUS_VERSION on update failure | ✅ Created (in update.t27) |
| 8 | `cache.t27` | Cache integration — .t27/cache for faster repeated operations | ✅ Created |

### Doctor (`doctor.t27`)
- **Pareto priority**: #1 most important check
- Checks: Node >= 24.9, DSH engine, profile git spec, panel tests (39/39), GODMODE skills, economy, pane-first, claim-guard, claim-seams
- Output: PASS/FAIL with reason for each check
- Health: HEALTHY / DEGRADED / UNHEALTHY
- Exit codes: 0=healthy, 1=degraded, 2=unhealthy
- Idempotent: safe to rerun always
- Read-only: no state changes

### Verify (`verify.t27`)
- **Pareto priority**: #2 after doctor
- Verifies: required files exist, skill files present, structure consistency
- Outcome: INTACT / CORRUPTED / MISSING
- Integrity: SHA256 hash comparison (actual hashes computed in execution layer)
- Aggregated result: all checks must pass for "INTACT"
- Read-only: no file modifications

### Update (`update.t27`)
- **Pareto priority**: #3 after doctor + verify
- Update workflow: check → download → verify → apply → (if failed) rollback
- Rollback: restore to PREVIOUS_VERSION (0.9.0) on update failure
- Status: UP_TO_DATE / UPDATE_AVAILABLE / UPDATE_IN_PROGRESS / UPDATE_FAILED / UPDATE_SUCCEEDED
- CLI: `--update` flag in dsh-tui

### Secrets-Guard (`secrets-guard.t27`)
- **Critical**: owner rule enforcement — "Never commit a secret" (2026-10-05)
- Detects: passwords, API keys, tokens, DeepSeek API keys, git credentials
- Rules: 5 pattern-matching rules (password, api-key, token, deepseek-key, git-credential)
- Exit codes: 0=clean, 1=secrets detected (blocker), 2=error
- Owner rules: "After cloning, run lefthook install" + CI secret-scan gitleaks job
- **Never commit secrets** — canonical rule in gHashTag/t27 .gitleaks.toml (PR #6433)

### Versioning (`versioning.t27`)
- **semver 2.0.0** compliant: MAJOR.MINOR.PATCH
- Increment rules: MAJOR (breaking changes, owner GO required), MINOR (new features, backwards-compatible), PATCH (bug fixes, backwards-compatible)
- Current: `1.0.0` (STABLE)
- Changelog: CHANGELOG.md at repository root, entry required for every release
- Breaking changes require explicit owner GO signal
- Version comparison: component-wise numeric

### Cache (`cache.t27`)
- **Pareto priority**: #8 (lowest of eight)
- Cache directories: `.t27/cache`, `.t27/logs`, `.t27/state`
- Operations: init, get, set (with TTL), touch (access count), prune (remove expired)
- Validity check: integrates with verify.t27
- Hit rate: 0.0 to 1.0 float
- TTL defaults: weak=300s, default=3600s, strong=86400s
- CLI: `--cache` flag in dsh-tui

## Source-of-Truth Logic (T27_LOGIC_SOURCE_OF_TRUTH_V1)

### Orchestrator (`orchestrator.t27`)
- Supervises: agent worktrees, task lifecycle, GODMODE state
- Worktree states: IDLE / WORKING / BLOCKED / DONE / ERROR
- Max concurrent tasks: 3
- Idle detection: 5-minute threshold (configurable)
- Resume supervision: check can_resume(), restore state from `.t27/state/`
- GODMODE component health: load status of all 5 composed skills
- CLI: `orchestrator supervise`, `orchestrator resume`, `orchestrator idle`

### Pareto Priority System
```text
1. doctor — environment doctor (most critical)
2. verify — integrity verifier
3. update — package update mechanism
4. secrets-guard — secret protection
5. CI — GitHub Actions auto-tests
6. versioning — semver + changelog
7. rollback — update failure recovery
8. cache — performance optimization
```

### GODMODE Broadcast (`godmode-existing.SKILL.md` reference)
- Composed from 11 existing skill families (already in skills/)
- Orchestrator supervision integrates with GODMODE
- Agent visibility from ORCA into T27OS
- All logic in .t27, no ad-hoc scripts

### Setup (`t27-setup.sh` reference)
- Idempotent: safe to rerun
- Logging: writes to `.t27/logs/setup.log`
- Environment check: git, node presence
- State dirs: `.t27/state`, `.t27/cache`, `.t27/logs`
- Cache init: `.t27/cache/index.json`
- Worktree registration: `.t27/state/worktrees.log`

## Profile Configuration

### `dsh-profile-web.json`
**Key feature**: `@local/t27-gateway` uses `github:gHashTag/t27-gateway-panel` (git spec), NOT `link:/path`.

This is the **key to portability** — the panel is installable from a fresh GitHub clone anywhere without `t27c` or build step.

**Profile bundles** (20 bundles total, including t27-gateway, t27-mcp, browseros-neo-mcp, etc.)

**cordis.patch.yml** patch layer:
- T27OS key pool wiring (DeepSeek key dead → z.ai pool route)
- Provider-first selector: T27 → Lagger (native T27 Ladder on 127.0.0.1:3131)
- AUTO (all free) model rotation
- Security: no key values written in file; credential rotation separate owner gate

### `cordis.patch.yml` detailed
- `ui-settings-general` — welcome notice version
- T27OS key pool (DeepSeek UNFUNDED → z.ai pool route)
- Provider-first selector (T27 → Lagger, AUTO all-free)
- Earlier parked providers in `providers.parked-20261122.yml`

## Panel Specification

### `specs/gateway_ui.t27`
**Panel layout law** (18 test blocks verified):
- `TOOLBAR_FLEX_WRAP_MODE` — `flex-wrap: wrap`
- `LONG_TEXT_WRAP_MODE` — `overflow-wrap: anywhere`
- `PANEL_PADDING_PX`, `TOOLBAR_GAP_PX`, etc.

**Verification**: Fresh clone → `node --test test/*.test.mjs` → 39/39 pass

**Before/after measurements** (BrowserOS neo, viewport 450x799):
| node | BEFORE | AFTER |
|---|---|---|
| PANEL ROOT | 203 / 407 (overflow 204) | 203 / 203 (overflow 0) |
| toolbar row | 179 / 395, nowrap | 179 / 179, flex-wrap wrap |
| select #1 | 144 | 144 (min 60, max 160) |
| ... | ... | ... |

## Diagnosis

### `docs/gateway-panel-diagnosis.md`
Full 4-part diagnosis:
- Part 1: Broken layout (now fixed) — toolbar, long path, overflow
- Part 2: ORCA unblocked via Node upgrade
- Part 3: WIP spec cleanup
- Part 4: Status dashboard

**Verdict**: Panel layout fixed (overflow 204px → 0px; toolbar flex-wrap: wrap; long path breaks with overflow-wrap: anywhere). Audit zeros are separate honest fail-closed state. ORCA unblocked via Node upgrade to v26.13.1.

## Transfer Instructions (7 steps)

### Step 1: Install Node.js (v26+)
```bash
brew install node@26
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
node --version    # should show v26.x.x
```

### Step 2: Install DSH and ORCA
```bash
dsh --version     # v26.13.1
dsh-tui --version # v0.20.2
```

### Step 3: Restore DSH Profile
```bash
mkdir -p ~/.dsh/profiles/web
cp /path/to/ORCA_TRANSFER/profiles/dsh-profile-web.json ~/.dsh/profiles/web/package.json
cp /path/to/ORCA_TRANSFER/profiles/cordis.patch.yml ~/.dsh/profiles/web/cordis.patch.yml
cd ~/.dsh/profiles/web && pnpm install
```

### Step 4: Start ORCA
```bash
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
dsh-tui
# Follow TUI prompts to auto-initialize profile
```

### Step 5: Run Doctor (verify environment)
```bash
dsh-tui --check doctor
# → PASS/FAIL for each of 10 checks
# Summary: N / 10 checks passed
# Health: HEALTHY / DEGRADED / UNHEALTHY
```

### Step 6: Verify Integrity
```bash
dsh-tui --check verify
# → INTACT / CORRUPTED / MISSING
# Package integrity checked
```

### Step 7: Load GODMODE Skill
```bash
mkdir -p ~/.claude/skills
cp /path/to/ORCA_TRANSFER/skills/godmode-existing.SKILL.md ~/.claude/skills/godmode-existing.SKILL.md
# Then in session: load skill godmode-existing
```

### Optional: MoE + AUTO FREE Verification
```bash
# Run MoE + AUTO FREE tests (100% pass)
t27c test-report models/tests/*.t27

# Run Coder T27 sync verification
t27c test-report logic/coder_t27_sync.t27
```

### Optional: Update / Rollback
```bash
dsh-tui --update    # check for updates, apply, rollback if needed
dsh-tui --cache stats  # show cache hit rate
```

---

**MoE + AUTO FREE Addition (new)**

### `models` directory — MoE + AUTO FREE work products
- **catalog/*.json**: free_models.json, local_models.json, paid_models.json (3 files)
- **routing/*.t27**: auto_free.t27, model_fallback.t27, moe_router.t27, privacy_policy.t27 (4 files)
- **benchmarks/*.json**: cost.json, latency.json, task_quality.json (3 files)
- **tests/*.t27**: auto_free_selection.t27, moe_expert_match.t27, paid_call_approval.t27, privacy_local_first.t27 (4 files)

### `models/t27-moe-auto-free` skill directory
- **SKILL.md**: MoE + AUTO FREE reusable skill (2203 bytes)
- **coder_t27_sync/SKILL.md**: Coder T27 output contract skill (2257 bytes)

## Coder T27 Sync Contract
### `logic/coder_t27_sync.t27`
- **Purpose**: T27L machine-readable handoff and synchronization contract for Coder T27 registered in the T27B house
- **Key invariants**: 
  - 999 = 27 + 27*36 (capacity invariant)
  - 36 subagents per core
  - 27 core agents
  - 27 houses (T27A..T27Z + T27#)
  - Coder T27 registered as external_actor in T27B house
  - Handoff channel: T27L
  - Status: waiting_on_artifacts

---

**ORCA + T27 Transfer Package — `.t27` source-of-truth hardening enabled.**

- **Node version**: Always use v26.13.1+ (Homebrew node@26). ORCA requires Node ≥24.9.
- **Profile**: The `@local/t27-gateway` entry uses `github:gHashTag/t27-gateway-panel` (git spec), NOT `link:/path`. This is the key to portability.
- **GODMODE**: Composed from 11 existing skill families. No patterns were invented from scratch.
- **Owner decisions**: All 3 executed — profile translated, Node upgraded, WIP spec reverted.
- **Secrets**: Never commit secrets — canonical rule, gitleaks in CI, lefthook pre-commit.
- **Hardening**: ORCA_TRANSFER_HARDENING_V1 — doctor → verify → update → secrets-guard → versioning → cache (Pareto order).
- **Source-of-truth**: All agent logic in `.t27` — orchestrator, Pareto, GODMODE broadcast, setup.

## Quick Start (one-liner)

```bash
# On new machine:
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
git clone https://github.com/gHashTag/orca-t27-transfer.git
cd orca-t27-transfer
# Follow TRANSFER_README.md steps 1-7
# Or: load skill godmode-existing + dsh-tui
```

---

**ORCA + T27 Transfer Package — `.t27` source-of-truth hardening enabled.**