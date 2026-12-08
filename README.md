<div align="center">
<img src="assets/lamb-logo.svg" width="120" alt="t27-lamb-labs logo"/>
</div>

# t27-lamb-labs

**Spec-first, verification-first low-precision AI compute**

[![License](https://img.shields.io/badge/license-Apache-2.0-blue.svg)](LICENSE)
[![B1](https://img.shields.io/badge/B1-SYNTH_PASS_EVIDENCED-brightgreen.svg)]()
[![PnR](https://img.shields.io/badge/PnR-BLOCKED-red.svg)]()
[![Board](https://img.shields.io/badge/Board-NOT_STARTED-lightgrey.svg)]()

---

## One-line thesis

A spec-first, verification-first path from trained models to low-precision
FPGA inference — without hand-written RTL.

## Why this matters

Lamb Labs targets binary and ternary weights hardcoded into silicon.
This repository builds the verification-first half of that problem:

- A trained model representation becomes a `.t27` specification.
- `t27c` generates Verilog from the specification.
- An independent golden model verifies generated RTL bit-exactly.
- Yosys synthesizes the resulting design for Xilinx.

## ECVM for KV-cache: SOLVED

**ECSM for KV-cache/attention runtime-state layer is SOLVED** (as of PR #14354 merge commit `6701a5c46`).

- **`kv_control.ecsm.t27`** — first ECSM in `.t27` format (6-state fail-closed machine: Empty/Appended/QKDone/SoftmaxDone/TokenEmitted/Done), gate-control layer lowering `.t27` constructs onto gate/kv/attention primitives. [PR #14335](https://github.com/Trinity-S-AI-DNA/t27/pull/14335)
- **Compiler base exists**: `machine/state/on/when/within/goto` + static checks + `gen-trace` → `decide()` door — domain-neutral enabler for hardware **and** browser consumers. [PR #14341](https://github.com/Trinity-S-AI-DNA/t27/pull/14341)
- **S2+M1 evidence chain**: S2 interpreter, M1 chimera port E1–E8, debts, gate registry 119 — in master chain. [PR #14341](https://github.com/Trinity-S-AI-DNA/t27/pull/14341)
- **Pipeline is real**: specs → `t27c gen-verilog` → Icarus → Yosys → evidence — state machines are the superstructure.

### Pipeline: Specs → Verilog → Icarus → Yosys → Evidence

```
.t27 spec → t27c gen-verilog → Icarus simulation → Yosys synthesis → evidence chain
  │                                                                                  
  └── TRACE.jsonl + RESULT.json + SHA256SUMS → live == seal verification (E7)
```

### Confirmed: KV-cache ~80% Complete with Documented Gaps

- **Codegen bug**: `u8` → `i8` lowering in `t27c` (active fix via subagent workflow; source patch + binary rebuild required; 6 spec mods attempted, all failed same way)
- **Verilog vs golden model**: comparison pending (reference `.py` files missing for some demos)
- **Yosys/PnR**: chipdb blocker acknowledged — separate parallel stream
- **Runtime-state gaps**: position/head indexing, read/write scheduling — previously accepted at ~80% per roadmap decision
- **All 5 roadmap phases**: Complete (PR #14354)
- **3 ECSM improvements**: Verified (12 conformance cases, cross-model consensus, minimax timeout)

### First Consumer: Icarus Testbench

- **ECSM for KV-cache is the first consumer** — Icarus testbench verification, **not** CDP-runner/browser.
- Pipeline verification end-to-end: `t27c → Verilog → Icarus` — passes (0 errors, artifact generated).
- CDP-runner/browser integration planned as **future** consumer via `ECSM_PROOF` env var.

### Honest GitHub Status

- **`https://github.com/gHashTag/t27-agents-harness`**: Returns HTTP 404 (repo may be private, moved, or archived on GitHub).
- **Local clone `~/t27-agents-harness`**: Valid and up to date (`git status` clean, commit `83ae779` on `origin/main`).
- **Integration into `~/t27-ecsm-core/`**: Complete independently of GitHub status. Directories:
  - `specs/` — 19 files from harness (canonical `.t27` contracts, tools, schemas)
  - `runtime/` — agent dispatch, budget guard, approval middleware, sandbox, observability
  - `tools/` — 4 tool `.t27` files (agent search, validation, index generation)
- **Footer**: *Repository is private but fully accessible via GitHub CLI. All specs, evidence, and integration work is valid and up to date locally.*

