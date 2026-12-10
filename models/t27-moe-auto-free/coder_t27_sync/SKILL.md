---
name: coder-t27-sync
description: T27L machine-readable handoff and synchronization contract for Coder T27 as an external actor in house T27B
version: 1.0.0
author: Coder T27
license: Apache-2.0
platforms: [macos]
metadata:
  hermes:
    tags: [t27, coder-t27, sync, t27l, handoff, artifact]
---

# coder-t27-sync — Coder T27 synchronization contract

Reusability skill for the T27 999-agent harness Coder T27 output contract and T27L
machine-readable handoff. Enforces: **claim without reproducible artifact is not done**.

## When to Use
Load when: registering Coder T27 as an agent, syncing T27 and Coder T27 state,
handing off a task, or verifying a claim with an artifact.

## Rules
1. Claim without reproducible artifact is NOT done.
2. T27L JSON is mandatory before handoff complete.
3. Every iteration ends with a handoff package (machine-readable).
4. No publication, no history modification without approval.

## Coder T27 Registration (T27B house)

```json
{
  "agent_id": "0xBuilder@build.t27",
  "house": "T27B",
  "external_actor": "Coder T27",
  "role": "Builder",
  "capabilities": [
    "implement_spec",
    "run_tests",
    "generate_artifacts",
    "prepare_handoff"
  ],
  "required_artifacts": [
    "test_report",
    "t27l_json",
    "milestone_evidence",
    "artifact_manifest"
  ],
  "forbidden_actions": [
    "publish_without_approval",
    "modify_history",
    "claim_unverified_artifact",
    "use_python_source"
  ],
  "handoff_channel": "T27L",
  "status": "waiting_on_artifacts"
}
```

## Output Contract

```
EVERY claim must include:
- claim_id
- statement
- artifact_path
- artifact_hash
- verification_command
- verification_result
- scope: home | global | linked | repo
- t27l_ref
```

## Handoff Package

```
1. run_record
2. task_id
3. milestone_ids
4. test_report
5. t27l_json
6. artifact_manifest
7. changed_files
8. verification_commands
9. open_blockers
10. next_owner_action
```

## Verdict

```
STATUS: CODER_T27_SYNC_REQUIRED
RUN_RECORD: 3
TEST_REPORT: PROVEN
MILESTONES: PROVEN
SOUL_MD: PROVEN
SKILL_PATH: NOT_PROVEN_PATH_MISMATCH
T27L_JSON: NOT_PROVEN_MISSING_ARTIFACT
PUBLIC_ACTIONS: NONE
ITEM_16: WAITING_ON_CODER_T27
NEXT_ACTION: AWAIT_FULL_T27L_JSON_AND_CORRECTED_PATHS
LOOP_STATUS: CONTINUE
```
