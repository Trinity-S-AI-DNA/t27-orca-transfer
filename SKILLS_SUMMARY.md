# ORCA + DSH + T27 Skills Summary

## Composed Skills (from the ecosystem)

### `godmode-existing.SKILL.md`
**Philosophy**: DRY — Do Not Repeat Yourself. Compose GODMODE from existing patterns.

**Loaded Skills (11 families, one home each)**:
| Skill | Purpose in GODMODE |
|---|---|
| `existing-gates` | 12 checkers + 13 CI gates foundation (trinity-fpga) |
| `claim-seams` | 6 ways a measurement becomes a false sentence |
| `claim-guard` | Ternary format claim rules & suppression (2026-08-09) |
| `fact-guard` | Number re-polling, AGREES/DISAGREES/UNCHECKED |
| `instrument-calibration` | 11 measurement failure modes |
| `status-dashboard` / `status_dashboard_report` | Six-field report format |
| `only-t27` | .t27-first policy enforcement |
| `economy-work-mode` | Cheapest path first, free backend cascade |
| `pane-first` | T27 OS pane delivery & slot watchdog |
| `dsh-free-ladder` | Provider ladder, free/backend cascade |
| `social-command-deck` | Channel control surface, OAuth reality |

**GODMODE Composition Flow** (from the skill):
1. LOAD existing-gates FIRST (before any new checker)
2. LOAD claim-seams BEFORE writing public sentences
3. LOAD claim-guard BEFORE publishing format claims
4. LOAD fact-guard TO re-poll numbers
5. LOAD instrument-calibration TO calibrate measurements
6. LOAD only-t27 TO enforce .t27-first policy
7. LOAD status-dashboard TO format all reports
8. WIRE ORCA ↔ T27OS visibility using the composed map
9. ADD owner gates for dangerous actions
10. COMPOSITE REPORT using status-dashboard format

**ORCA ↔ T27OS Visibility Wire** (6 categories):
1. **Agent Roster** — ORCA → /resume → tab per agent; T27OS → lane/ directory
2. **Task Tracking** — ORCA → /tree → task DAG; T27OS → lane/REPORT.md
3. **Gate Status** — ORCA → doctor → pre-flight checks; T27OS → spec + t27c check
4. **Blocker Identification** — ORCA → notifications → approvals/questions; T27OS → existing-gates + claim-seams
5. **Session Status** — ORCA → /resume / /home → session manager; T27OS → ~/.t27os/ → pty state
6. **Audit Status** — ORCA → fact-guard re-poll → AGREES/DISAGREES/UNCHECKED; T27OS → fact-guard + claim-audit-lab → five labels

**Owner Gates for Dangerous Actions** (7 categories):
| Action | Required Gate | Reference |
|---|---|---|
| Publish new claim | claim-guard + claim-audit-lab | Verify label, check retracts |
| Modify .t27 spec | existing-gates + only-t27 | Check 25 tools, enforce .t27 |
| ORCA agent spawn | economy-work-mode + pane-first | Cost check, pane availability |
| Change provider | dsh-free-ladder | Free/backend cascade verification |
| Change status-dashboard format | status-dashboard + owner approval | six-field report integrity |
| ORCA restart | pane-first + SLOT_WATCHDOG | Max 5min idle, then kill/restart |

**Acceptance Criteria** (11 checkpoints):
- existing-gates loaded FIRST ✅
- claim-seams loaded BEFORE public sentences ✅
- claim-guard loaded BEFORE format claims ✅
- fact-guard re-polling active ✅
- instrument-calibration mindset active ✅
- only-t27 .t27-first enforced ✅
- status-dashboard format used ✅
- ORCA ↔ T27OS visibility wired ✅
- agent status visible from ORCA ✅
- gate status trackable ✅
- audit workflow functional ✅
- owner gates intact ✅
- no duplicate pattern creation ✅
- evidence-based throughout ✅

---

### `economy-work-mode.SKILL.md`
**T27OS ECONOMY & WORK MODE V2**:
- **Default execution path**: QUEEN → T27 OS pane (free tier glm-4.5-flash, then `:free`)
- **Free backend overload**: verify delivery, reduce scope, try another free backend
- **Paid model**: requires existing owner approval, confirmed budget, deliverable justification
- **No automatic escalation** to paid models on pane failures alone
- **Cheapest path first** policy

---

### `pane-first.SKILL.md`
**T27 OS pane delivery**:
- **PTY_AUTO_SUBMIT_POLICY**: after every `T27OS_CTL=write` that sends a brief, wait max 60s and read scrollback once. If brief unsent → read pane state, confirm correct pane_id and unsent brief, then send Enter (max 3 retries, idempotent). Never send Enter into shell prompt, confirmation dialog, or unknown pane state. If still stuck after 3 retries → set lane COST_BLOCKED and report.
- **SLOT_WATCHDOG_POLICY**: any pane running > 5 min without target/REPORT.md → read scrollback. If prompt waiting for Enter → confirm it's the brief input, then auto-submit once. If cannot unblock → kill pane and restart lane.

---

### `claim-guard.SKILL.md` (2026-08-09)
**Ternary format claim rules**:
- **Never claim** "best-in-class" / "лучший формат" (int8 ahead by ~3%)
- **Never attribute** multiplier-freedom to the format (the network does that)
- **Never claim** FPGA decode advantage (32 LUT either way)
- **Say narrowly**: "fixed field beats tapered formats by 2.4–6.4× on XC7A200T, 18 formats"
- **Retracted**: TNF, TEF → codebase says GF-T

**6 forbidden statements with counter-facts**.

---

### `claim-seams.SKILL.md`
**6 ways a true measurement becomes a false sentence** (distilled from 66 anomaly-register entries, not one measurement was wrong):

| Seam | Tell |
|---|---|
| 1. Qualifier dropped in transit | Number remarkable without measurement condition |
| 2. Subject swapped | Same value on two different devices |
| 3. Competitor's number | Project's own numbers shown as theirs |
| 4. Same number under two labels | Two different labels for same number |
| 5. The meta drift | Model drift over time |
| 6. The phantom source | Source cited but doesn't exist |

**Load before** writing any public sentence carrying a number.

---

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

---

## Panel Specification

### `specs/gateway_ui.t27`
**Panel layout law** (18 test blocks):
- `TOOLBAR_FLEX_WRAP_MODE` — `flex-wrap: wrap` (toolbar row wraps at every width)
- `LONG_TEXT_WRAP_MODE` — `overflow-wrap: anywhere` (long source path breaks with generated mode)
- `PANEL_PADDING_PX`, `TOOLBAR_GAP_PX`, `TOOLBAR_CONTROL_MAX_PX`, `TOOLBAR_CONTROL_MIN_PX`
- `TOOLBAR_INPUT_BASIS_PX`, `INPUT_MIN_WIDTH_PX`

**Verification**: Fresh clone → `node --test test/*.test.mjs` → 39/39 pass

**Before/after measurements** (BrowserOS neo, viewport 450x799):
| node | BEFORE | AFTER |
|---|---|---|
| PANEL ROOT | 203 / 407 (overflow 204) | 203 / 203 (overflow 0) |
| toolbar row | 179 / 395, nowrap | 179 / 179, flex-wrap wrap |
| select #1 | 144 | 144 (min 60, max 160) |
| select #2 | 91 | 91 (min 60, max 160) |
| input | 88 | 168 (min 80, max 160) |
| button "Retry" | 49 | 49 |
| detail line (path) | 179 / 214 | 179 / 179, overflow-wrap: anywhere |
| panel over "54%" widget | 204 px | 0 px (panel right 351, widget left 363) |

---

## Diagnosis

### `docs/gateway-panel-diagnosis.md`
**Full diagnosis document** covering:
- Part 1: Broken layout (now fixed) — toolbar, long path, overflow
- Part 2: ORCA unblocked via Node upgrade
- Part 3: WIP spec cleanup
- Part 4: Status dashboard
- Evidence-based verdict on audit zeros (separate from layout fix)
- All owner decisions executed

**Verdict**: Panel layout fixed and confirmed (overflow 204px → 0px; toolbar flex-wrap: wrap; long path breaks with overflow-wrap: anywhere). Audit zeros are a separate honest fail-closed state (producer absence, path mismatch). ORCA unblocked via Node upgrade to v26.13.1.

---

## Transfer Instructions (in TRANSFER_README.md)

Complete step-by-step instructions for transferring the ORCA + T27 setup to another machine, including:
1. Install Node.js v26+
2. Install DSH and ORCA
3. Restore DSH profile (git spec, not link:)
4. Start ORCA
5. Verify panel on :3081
6. Load GODMODE skill
7. Verify key components

**All 3 owner decisions executed**:
1. ✅ Profile translation (link: → git spec)
2. ✅ Node upgrade (v22.22.0 → v26.13.1)
3. ✅ WIP spec cleanup (reverted, working tree clean)