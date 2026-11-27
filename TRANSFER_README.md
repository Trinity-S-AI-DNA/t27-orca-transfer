# ORCA + T27 Transfer Package

This package contains all the configuration, skills, and work needed to transfer ORCA + T27 setup to another machine.

## Contents

```
/ORCA_TRANSFER/
  skills/           - All composed/relevant skills
  profiles/         - DSH profile configuration
  specs/            - Panel spec files
  configs/          - Additional configuration
  docs/             - Diagnosis and reports
  TRANSFER_README.md - This file
```

## Key Files

### 1. DSH Profile Configuration (`profiles/`)
- `dsh-profile-web.json` — Live web profile with `@local/t27-gateway` translated to `github:gHashTag/t27-gateway-panel`
- `cordis.patch.yml` — Patch layer for model routing, provider selection, and t27-gateway enablement

### 2. Composed Skills (`skills/`)
- `godmode-existing.SKILL.md` — GODMODE orchestrator composed from 11 existing skill families
- `economy-work-mode.SKILL.md` — Cheapest path first, free model default policy
- `pane-first.SKILL.md` — T27 OS pane delivery, PTY auto-submit, slot watchdog
- `claim-guard.SKILL.md` — Ternary format claim rules & suppression (2026-08-09)
- `claim-seams.SKILL.md` — 6 ways a true measurement becomes a false sentence

### 3. Panel Specification (`specs/`)
- `gateway_ui.t27` — Panel layout law with toolbar wrap, long-text wrap, overflow settings
- `client.js` — Client logic reading generated values from spec

### 4. Diagnosis and Reports (`docs/`)
- `gateway-panel-diagnosis.md` — Full layout + ORCA diagnosis

## Transfer Instructions

### On the NEW MACHINE:

#### Step 1: Install Node.js (v26+)
```bash
# Using Homebrew (recommended)
brew install node@26
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
node --version    # should show v26.x.x
```

#### Step 2: Install DSH and ORCA
```bash
# DSH is already on system from Homebrew
dsh --version     # v26.13.1
dsh-tui --version # v0.20.2
```

#### Step 3: Restore DSH Profile
```bash
# Copy the profile config
mkdir -p ~/.dsh/profiles/web
cp /path/to/ORCA_TRANSFER/profiles/dsh-profile-web.json ~/.dsh/profiles/web/package.json
cp /path/to/ORCA_TRANSFER/profiles/cordis.patch.yml ~/.dsh/profiles/web/cordis.patch.yml

# Install bundles (may take a few minutes)
cd ~/.dsh/profiles/web && pnpm install
```

#### Step 4: Start ORCA
```bash
export PATH="/opt/homebrew/opt/node@26/bin:$PATH"
dsh-tui
# Follow the TUI prompts to auto-initialize profile
```

#### Step 5: Verify Panel on :3081
```bash
# The panel should be serving on http://127.0.0.1:3081
# Fresh clone test:
git clone https://github.com/gHashTag/t27-gateway-panel.git /tmp/clone-check
cd /tmp/clone-check && node --test test/*.test.mjs
# → 39/39 pass
```

### 6. Load GODMODE Skill
```bash
# Place the skill file where OpenCode can find it
mkdir -p ~/.claude/skills
cp /path/to/ORCA_TRANSFER/skills/godmode-existing.SKILL.md ~/.claude/skills/godmode-existing.SKILL.md

# Then load it in your session:
# load skill godmode-existing
```

### 7. Verify Key Components
- `dsh-tui doctor` → ✓ node, ✓ dsh, ✓ pnpm
- Panel fresh clone → 39/39 pass
- ORCA starts successfully
- Profile uses git spec (not link:)

## What This Enables

1. **ORCA (dsh-TUI)** — Fully functional TUI for agent orchestration
2. **Panel on :3081** — Layout-fixed, published, 39/39 tests pass
3. **GODMODE orchestrator** — Composed from existing patterns, makes agent work visible from ORCA into T27OS
4. **Profile portability** — Git spec (not local link:) means the panel is installable from fresh clone anywhere
5. **T27 OS integration** — Pane-first, economy-work-mode, claim-guard, claim-seams all active

## Notes

- **Node version**: Always use v26.13.1+ (Homebrew node@26). ORCA requires Node ≥24.9.
- **Profile**: The `@local/t27-gateway` entry uses `github:gHashTag/t27-gateway-panel` (git spec), NOT `link:/path`. This is the key to portability.
- **GODMODE**: Composed from 11 existing skill families. No patterns were invented from scratch.
- **Owner decisions**: All 3 executed — profile translated, Node upgraded, WIP spec reverted.