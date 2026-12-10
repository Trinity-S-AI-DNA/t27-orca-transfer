---
name: t27-moe-auto-free
description: MoE expert dispatch + AUTO FREE model routing (prefer local > free > cached > open_weights; paid requires owner approval)
version: 1.0.0
author: Coder T27
license: Apache-2.0
platforms: [macos]
metadata:
  hermes:
    tags: [t27, moe, auto-free, model routing, capacity, 999]
---

# t27-moe-auto-free — MoE + AUTO FREE model routing

Reusable skill for the T27 999-agent harness model routing layer. Implements the
**Mixture-of-Experts over agents and tools** dispatch and the **AUTO FREE** cost/privacy
policy: prefer local > free > cached > open_weights, paid models require owner approval.

## When to Use
Load when adding model routing to a T27 harness, adding free/local model support,
adding MoE expert dispatch, or preventing silent paid-model usage.

## Rules
1. `.t27` is the only source language — no `.py` files in the repo.
2. JSON is data, not source logic.
3. AUTO FREE prefers local, free, cached resources.
4. Paid calls require explicit owner approval.
5. Every expert must have explicit capability and tool scope.
6. Every routing decision must be auditable.

## Input Contract
```
INPUT:
  - task
  - house
  - capability
  - risk_class
  - budget
  - privacy_class
  - available_models
```

## Output Contract
```
OUTPUT:
  - selected_experts
  - selected_model_tier
  - execution_plan
  - fallback_plan
```

## MoE Invariants
```
INVARIANT:
  - No expert without matching capability.
  - No tool without explicit scope.
  - No paid model without approval.
  - No unbounded expert fan-out.
```

## Agent fields (registry)
Every agent record in `registry/` may carry:

```json
{
  "model_preferences": {
    "auto_free": true,
    "preferred_tiers": ["local", "free", "cached"],
    "max_context_tokens": 16000,
    "quality_floor": "verified",
    "privacy_class": "local_first"
  },
  "moe_role": {
    "expertise": ["build_planning", "delegation"],
    "can_lead": true,
    "can_review": false,
    "max_parallel_experts": 4
  }
}
```

## Verification
```
VERIFY:
  - all .t27 specs pass (11 new models/tests + existing suite)
  - no .py files in repo
  - no wildcard MCP grants
  - paid calls blocked without approval
  - registry remains 999 / 27 / 972
```
