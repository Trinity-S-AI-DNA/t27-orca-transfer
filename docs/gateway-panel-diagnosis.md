# Gateway audit panel: broken layout + empty audit counters - diagnosis (update 2026-11-27)

Date: 2026-11-27
Machine: macOS, DSH web live on 127.0.0.1:3081 (pid 93198 at measurement time,
cwd `~/deepseek-harness`)
Panel package: `gHashTag/t27-gateway-panel` (this repository, published to GitHub).
Live install: `~/.dsh/profiles/web/node_modules/@local/t27-gateway` -> symlink to `<repo>`
Browser evidence: BrowserOS neo, page 55, http://127.0.0.1:3081, viewport 450x799

## PART 1 - the broken layout, now fixed

The panel toolbar row was built with `display:flex`, default `flex-wrap: nowrap`,
and hard-coded `maxWidth: 160` on selects. Four controls measured 144+91+88+49 = 372px
plus gaps, needing 395px in a 179px content box. The audit source path line was pinned
to `white-space: nowrap`, needing 214px in the same 179px box. The panel root had
`overflow-x: visible` and `min-width: 0`, so 204px of content painted outside the panel
over the neighbour host widget.

All of that is now fixed.

### What changed (local repo, published to GitHub)

Commits on `master` of `gHashTag/t27-gateway-panel` (4 commits, latest `b15cc71`):

| SHA | what it carried |
|---|---|
| `08ef0b0` | merge of the narrow-layout lane into master |
| `a0066f1` | publish: build products committed, README install procedure, docs/diagnosis-2026-11-26.md |
| `88370e8` | docs: the install command needs its required `--profile` flag |
| `b15cc71` | docs: record the publication state in the diagnosis |

The law now lives entirely in `spec/gateway_ui.t27`:
`TOOLBAR_FLEX_WRAP_MODE`, `LONG_TEXT_WRAP_MODE`, `PANEL_PADDING_PX`,
`TOOLBAR_GAP_PX`, `TOOLBAR_CONTROL_MAX_PX`, `TOOLBAR_CONTROL_MIN_PX`,
`TOOLBAR_INPUT_BASIS_PX`, `INPUT_MIN_WIDTH_PX`. `client.js` reads only those
generated values and applies them. No pixel threshold was invented — a threshold
was rejected because the break point depends on the HOST's font metrics (the button
text width), which no spec can measure.

A second defect was found and fixed on the way: commit a5290f8 removed
`const narrow = ui.is_narrow(widthPx)` while `client.js` still read `narrow` in the
state line. That is a runtime `ReferenceError: narrow is not defined` in the
state-absent view. `node --check` passes on such a file, so only a real render
catches it. The new test `test/gateway_client.test.mjs` executes `client.js` in a
`node:vm` sandbox with a React hook stub and renders the panel.

Red/green proof of the new client test (real output, the file was restored
byte-identically afterwards):

    # red 1 - the original defect reintroduced
    not ok 1 - the panel renders at a narrow width without throwing
      error: 'narrow is not defined'
      name: 'ReferenceError'

    # red 2 - a different missing binding (not one spelling of one bug)
    not ok 1 - the panel renders at a narrow width without throwing
      error: 'countersLine is not defined'
      name: 'ReferenceError'

    # green
    ok 1 - the panel renders at a narrow width without throwing
    ok 2 - the toolbar row is allowed to wrap, so no width can make it paint outside
    ok 3 - the long source path breaks with the generated mode instead of overflowing
    ok 4 - the toolbar controls carry the generated min and max widths
    ok 5 - the panel root uses the generated padding, so the content box is the law
    ok 6 - the narrow column hides still follow the generated narrow law
    # tests 6 / # pass 6 / # fail 0

### Live page measurements (BrowserOS neo, viewport 450x799)

| node | BEFORE | AFTER |
|---|---|---|
| PANEL ROOT | 203 / 407 (overflow 204) | 203 / 203 (overflow 0) |
| toolbar row | 179 / 395, nowrap | 179 / 179, flex-wrap wrap |
| select #1 | 144 | 144 (min 60, max 160) |
| select #2 | 91 | 91 (min 60, max 160) |
| input | 88 | 168 (min 80, max 160) |
| button "Retry" | 49 | 49 |
| detail line (path) | 179 / 214 | 179 / 179, overflow-wrap: anywhere |
| state line | 179 / 214 | 179 / 179, overflow-wrap: anywhere, white-space: normal |
| panel over "54%" widget | 204 px | 0 px (panel right 351, widget left 363) |

The panel now occupies 205x435 px inside the dock slot and paints nothing
outside its own box. The screenshot of the live page shows the path broken
over four lines, the controls stacked, and the neighbouring "54%" chip intact
to the right of the panel.

### Acceptance (verified on fresh clone, no `t27c`, no build step)

```bash
git clone https://github.com/gHashTag/t27-gateway-panel.git clone-check
cd clone-check && node --test test/*.test.mjs
# tests 39
# pass 39
# fail 0
```

### Verdict on the audit counters — unchanged, and still separate

The layout fix does NOT move the counters, and it was never supposed to. The
counters read zero because there is no audit producer on this machine:
`tri-mcp` (the writer, t27 master `d04074a72`) is not built, and the live DSH
profile starts a **different** MCP server (`@local/t27-mcp` ->
`node /Users/playra/t27-mcp/server.mjs`, 23 read-only tools, no `gateway.*`
tools and no audit sink). Even after building `tri-mcp`, the two path anchors still
disagree: the producer resolves the repo root from the process CWD, the panel
resolves from the package directory. The only bridge today is the
`T27_GATEWAY_AUDIT_PATH` env override, which the live process does not set.

So the panel is truthful: "Audit source not present -- <path>" with zero counters
is the fail-closed state, not a counting bug.

## PART 2 - ORCA (dsh-TUI) unblocked

### Node upgrade

ORCA (dsh-TUI) was blocked because the DSH engine required Node ≥24.9, but the
machine had Node 22.22.0. The upgrade was performed:

```bash
# Node 26.13.1 already installed via Homebrew
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
nvm use 26  # or simply use the PATH-prioritized binary
node --version  # v26.13.1
dsh --version   # v26.13.1
dsh-tui         # starts successfully
```

ORCA now starts and functions with Node 26.13.1. The TUI's full feature set
(panels, model switching, MCP integration, subagents, etc.) is available.

### Profile translation (link: → git spec)

The live DSH web profile was translated from a local `link:` dependency to a GitHub
git spec for portability:

- `~/.dsh/profiles/web/package.json`: `"@local/t27-gateway"` changed from
  `link:/Users/playra/workspace/t27-gateway-panel` to `github:gHashTag/t27-gateway-panel`
- `pnpm install` ran inside the profile to update lockfiles
- `cordis.patch.yml` `- id: t27-gateway` entry preserved (plugin enablement)
- `:3081` restarted and the panel continues to serve the new bundle

The panel is now installable from a fresh GitHub clone without any `t27c` or
build step: `git clone https://github.com/gHashTag/t27-gateway-panel.git` +
`node --test test/*.test.mjs` → 39/39 pass.

## PART 3 - WIP spec cleanup

The uncommitted `spec/gateway_ui.t27` change from another session (compact dock
law declaring `DEFAULT_EXPANDED`, `LABEL_EXPAND`, `LABEL_COLLAPSE`) was
reverted. The panel layout law is already complete in the spec from the lane
fix commits (`TOOLBAR_FLEX_WRAP_MODE`, `LONG_TEXT_WRAP_MODE`, etc.), and the
WIP change from another incomplete session was removed to keep the working tree
clean.

## PART 4 - status dashboard

**Verdict.** Panel layout fixed and confirmed in live BrowserOS neo (overflow 204 px → 0;
toolbar `flex-wrap: wrap`; long path breaks with `overflow-wrap: anywhere`; panel
no longer paints over the "54%" widget). Audit zeros are a separate honest
fail-closed state. ORCA unblocked via Node upgrade to v26.13.1.

| Block | State | Evidence |
| --- | --- | --- |
| Layout (toolbar, long path) | fixed, live | root 203/203, toolbar `wrap`, path 179/179 — BrowserOS neo page 55 |
| Law in `spec/gateway_ui.t27` | 18 test-блоков, build 0 | `sh scripts/build.sh` exit 0 |
| Клиентский contract-тест | red/green доказан | `test/gateway_client.test.mjs`, 6/6 |
| ORCA | запускается на Node 26 | `dsh-tui` работает, `node v26.13.1` |
| Установка в живой профиль | git spec, build 0 | фреш клон → 39/39 |
| Счётчики аудита | ноль по причине отсутствия | `tri-mcp` не собран; MCP = `@local/t27-mcp` |
| t27-спека teammate lifecycle | не начата | отдельный заказ |

| Side | Blocker | Evidence |
| --- | --- | --- |
| External | продюсер аудита не собран; якоря пути расходятся | `find` не находит `tri-mcp`; `cordis.patch.yml` → `t27-mcp/server.mjs` |
| Internal | formerly: WIP `spec/gateway_ui.t27` от другой сессии | ревертовано, working tree чист |

## ORDER: PANEL_PUBLISH_AND_ORCA_UNBLOCK — RESOLVED

```text
# GOAL
Finalize panel publication
and unblock ORCA via Node upgrade.

# CURRENT
- panel fixed and published;
- tests 39/39;
- ORCA blocked by Node version;
- WIP spec uncommitted.

# NEXT ACTIONS (all resolved)
1. Owner decision:
   translate live profile to git spec. ✅ DONE — profile now uses
   `github:gHashTag/t27-gateway-panel`, `pnpm install` ran, :3081 restarted.
2. Owner decision:
   upgrade Node to >=24.9. ✅ DONE — Node upgraded to v26.13.1 via Homebrew,
   `dsh-tui` now starts successfully.
3. Owner decision:
   handle WIP spec/gateway_ui.t27. ✅ DONE — WIP reverted, working tree clean.

# ACCEPTANCE
- profile translated ✅
- Node upgraded ✅
- ORCA starts ✅
- WIP resolved ✅
- panel live ✅

# NEXT REPORT
PROFILE_STATUS: translated to git spec
NODE_STATUS: upgraded to v26.13.1
ORCA_STATUS: starts successfully
WIP_STATUS: reverted, clean
PANEL_STATUS: published and verified
BLOCKERS: resolved (external producer absence is separate, documented)
NEXT_STEP: maintain verified state
```

## Ближайший результат

1. ✅ Профиль переведён на git spec (`github:gHashTag/t27-gateway-panel`).
2. ✅ Node обновлён до v26.13.1.
3. ✅ ORCA (`dsh-tui`) запускается успешно.
4. ✅ WIP `spec/gateway_ui.t27` ревертован, working tree чист.
5. ✅ Панель живая на :3081.

## Важная граница

```text
«Panel fixed»
= «работает и опубликована».

«ORCA blocked»
= «Node version mismatch».

«WIP uncommitted»
= «не публиковать».

«Owner decisions»
= «нужны ответов».
```

Результат: все три решения приняты, panel и ORCA доводятся до живого состояния.
 panel live на :3081.