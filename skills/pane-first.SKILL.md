---
name: pane-first
description: HARD RULE (owner, 2026-11-22) -- every implement / port / fix / test / docs / search sub-task in a t27-family repo runs as a T27 OS pane on the free key tier ("Start a T27 OS pane"), never in this Claude session and never in a paid subagent. Load at the start of every task, before any Agent call, before writing any .t27 or code, and on "pane", "T27 OS pane", "Start a T27 OS pane", "cheaper", "save tokens", "limits", "5 hour limit", "лимиты", "дешевле", "панель".
---

# pane-first -- the default execution mode is a T27 OS pane

Owner, 2026-11-22: the 5-hour Claude limits run out because the session itself writes code and reads
large files. **The default for every sub-task is a T27 OS pane on the free key tier.** This session
only plans, writes the brief, verifies the diff and lands. It is the hard form of the earlier rules
(careful mode, `economy-work-mode`, `specs/claw/model_route.t27` TIER_PANE). Where they disagree, the
spec wins and this file gets fixed.

## What runs where

| Work | Where |
|---|---|
| Write or edit a `.t27` spec, fix a compile error, add tests, docs, port, wide search | **pane** (free tier) |
| Read 1-3 named files, one small edit (<= ~10 lines), a gh / git / list call | this session |
| Brief, review the diff, rerun the gates, PR, merge, report | this session |
| Pane failed the same lane twice | Sonnet subagent, after the owner approves the cost (no automatic paid escalation) |

A paid `Agent` call (Explore, general-purpose, creator...) is **not** the default. It needs one line
in the report that says why a pane could not do the job. Explore-style fan-out searches also go to a
pane with a "search and write FINDINGS.md" brief.

## The loop (mechanics live in skill `t27os-orchestra`; do not restate them here)

1. Lane worktree **inside this session's worktree** (`.lane/<slug>-<issue>`, add `.lane/` to
   `.git/info/exclude`), branch `lane/<slug>-<issue>` from fresh `origin/master`.
   The Write hook refuses writes into a sibling worktree.
2. Write the `.claude/settings.local.json` permission file there (`t27os-orchestra`, "Permission mode",
   including the `env` block for zig caches) and a `.lane-brief.md` with the task contract (skill `economy-work-mode`),
   the work-cheap / only-t27 / never-merge-others / dashboard lines, gates, LAND steps and REPORT.md fields.
3. Through the **Bash tool with `dangerouslyDisableSandbox: true`**, one verb per call. Do not use a Terminal tab:
   the Desktop terminal tool asks the owner to approve every line, and that dialog was the "5-hour" friction
   (measured 2026-11-22). Inside the sandbox the socket is unreachable. User settings allow `Bash(T27OS_CTL=*)`.
   This overrides the "Terminal tab" advice in `t27os-orchestra`.
   - `cd <lane> && T27OS_CTL=spawn T27OS_AGENT=0 T27OS_CWD="$PWD" ~/.t27os/t27os-pty`;
   - `T27OS_CTL=list ~/.t27os/t27os-pty` -- the new pane number must be in the table (a full table prints "spawned pane 0");
   - `T27OS_CTL=write T27OS_PANE=N T27OS_KEYS='read .lane-brief.md and do it' ~/.t27os/t27os-pty`.
4. Delivery check per PTY_AUTO_SUBMIT_POLICY (user CLAUDE.md): after about 60 s read the scrollback once and send `\r` only into the brief editor, at most 3 times.
5. Wait without polling: one background until-loop on `REPORT.md` in the lane folder. Do not do the pane's
   work yourself while it runs.
6. Verify: read the diff, rerun the gates yourself, then PR and merge on green (own-PR policy), and clean
   up the pane and lane (`self-cleanup`).

## Token rules for this session while panes work

- Do not read whole large files. Name the line range or let the pane read it.
- No sleeps, no polling ticks, no re-reading a report that has not changed.
- Short reports: the six fields + dashboard, nothing more.

## Rate limit and failure

- Free tier 429 / overloaded: the pane waits in place (WAITING_RATE_LIMIT). Never switch it to a paid model.
- No pane slot: queue the lane, do independent cheap work, and start it when a slot frees.
- Pane server down (`no server`): report BLOCKED; never start a second server (bare `t27os-pty` without `T27OS_CTL`).

## Traps

- 2026-11-22 `T27OS_CTL=read` gives only the oldest bytes (banner), useless for delivery. Check delivery via the pane's own
  transcript: the session id is in `ps -axo pid,command | grep "[c]laude --session-id"`, the file is
  `~/.claude/projects/<cwd with / and . as ->/<id>.jsonl`. `grep -c '"type":"assistant"'` > 0 means the brief was taken.
  `ps eww -p <pid>` shows `ANTHROPIC_MODEL` / `ANTHROPIC_BASE_URL`; check them to confirm the free tier, and never print a key var.

- 2026-11-22 Observed once (pane 3, session 3bd105d1), cause not proven: the first `write` on a fresh pane stayed
  unsent ("Removed 1 invisible character · review and press Enter to send"); the second `$'\r'` sent it. Before any
  extra Enter, read the screen and confirm it is the brief editor, not a permission prompt.

- 2026-11-22 `T27OS_CWD="$PWD"` with the tab's `cwd` set to the lane keeps the command short and under the 200-byte cap.

- 2026-11-23 A fresh claude pane in a trinity worktree opens on "5 new MCP servers found" and swallows the brief
  (pane 9 sat 30 min with no output). After spawn: wait 15 s, send `T27OS_KEYS=$'\e'` (reject all), then the brief.
  A lane with no report file after 30 min: kill the pane and respawn it.
- 2026-11-23 run_in_terminal allows 6 open tabs per session: close each tab right after reading it.
