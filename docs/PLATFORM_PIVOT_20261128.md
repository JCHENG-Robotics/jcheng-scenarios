# Platform pivot applied to the ore scenario — 2026-11-28

> Status: **Recorded** as of 2026-11-28. This document applies the approved
> ecosystem platform pivot to this catalog and to the `ore_sorting` scenario.
> It records declarations and their rationale only: no schema, runtime, device,
> DDS or motion path is added, and no compatibility or hardware claim is made.

The decision itself is owned by the ecosystem design record in the
`jcheng-design` checkout, `docs/ecosystem/17-platform-pivot.md` (branch
`docs/platform-pivot-20261128` at the time of writing), and
`docs/ecosystem/adr/0007-fixed-cell-piper-first.md`, both approved on
2026-11-28. This file records only what the SCEN layer does with that decision.

## 1. Decisions applied here

| ID | Decision | Effect in this repository |
|---|---|---|
| D1 | ArmPi Ultra platform `Frozen`, not `Archived` | The catalog stops treating the ArmPi Ultra as the research target. Existing ArmPi declarations and evidence stay in place and are not upgraded. |
| D3 | PiPER X is the production execution arm (6-DoF, CAN, fixed cell) | The successor research platform for the ore scenario is the AgileX PiPER X. |
| D6 | Evidence is re-established per platform; ArmPi `Verified` does not migrate | No ArmPi hardware result is cited for the successor. Offline results that never touch the platform keep their own scope. |

The successor device profile is `agilex.piper-x` in
[`jcheng-devices`](https://github.com/JCHENG-Robotics/jcheng-devices/blob/main/registry/devices/agilex.piper-x.yaml):
status `candidate`, verification `unverified`, six revolute joints, position
control, joint feedback to be confirmed, CAN 1 Mbps from vendor documentation
(not verified on hardware), no workspace envelope claimed, no measured reach or
payload, and no registered gripper.

**Freeze is not deletion.** The ArmPi freeze record in the `jcheng-design`
checkout, `docs/ecosystem/evidence/armpi-freeze-20261128/README.md`, keeps the
read-only demo, deployment files, image digest and rollback steps. This catalog
deletes, moves and re-labels nothing that belongs to ArmPi.

## 2. What "frozen" means in this catalog

- No scenario declaration, requirement rationale or acceptance claim names the
  ArmPi Ultra as the target. `tests/test_scenario_content.py` enforces that
  scenario files name no device at all.
- The `ore_sorting` declarations stay device-agnostic: no device ID, vendor,
  model or threshold that only makes sense on one arm. A device profile is
  matched later and never embedded in the scenario
  ([capability matching](CAPABILITY_MATCHING.md) §6).
- No threshold changes because of the pivot. Reach, payload, aperture, joint
  count and camera resolution are task and cell declarations; swapping the arm
  is not evidence that any of them changes. They stay `design_target` and
  `Unverified`.
- ArmPi research remains readable and citable **as ArmPi work**. The
  `jcheng-manipulation` baseline and the ArmPi evidence keep their own states
  and are not renamed, reinterpreted or merged into a successor result.

## 3. Effect on the ore scene-understanding stages

| Stage | Platform coupling | Disposition after the pivot |
|---|---|---|
| S0 research and design | None | Transfers unchanged. |
| S1 offline segmentation | None: ROS-free, no device | Transfers unchanged. Synthetic verification and the public-data baseline stay `Partially verified`; real-ore accuracy stays `Unverified`. |
| S1.5 depth segmentation backend | None: laptop GPU | Transfers unchanged. |
| S2 instance 3D visible geometry | Camera intrinsics/extrinsics and depth calibration | Re-run on the fixed cell before any successor claim. The fixed base removes chassis re-calibration, but the new mount still needs calibration. |
| S3 scene state | None: offline schema | Transfers unchanged. A cross-repository contract still needs a `jcheng-interfaces` proposal. |
| S4 multi-view association | External and wrist cameras; single-wrist assumption | Re-plan for a fixed external camera and an optional wrist camera on the PiPER link; the wrist path is deferred by the pivot. |
| S5 active perception / NBV | Arm model and simulation | Re-derive in the PiPER X simulation. Motion stays a system-layer authority. |
| S6 graspability | **5-DoF ArmPi assumption** | Re-derive for six joints and a parallel prismatic gripper. The existing 5-DoF score is not a successor result. |
| S7 applications/learning/benchmark integration | Contracts only | Unchanged; the scenario declarations remain the input. |
| S8 closed-loop sorting | Full cell and supervised execution | Blocked on P2/P3/P6. No ArmPi result transfers. |

## 4. Declaration changes in this change set

- `scenarios/ore_sorting/capability-requirements.yaml`: the reach rationale no
  longer cites a measured ArmPi capability; the payload, aperture and joint
  rationales state what remains unknown on the successor; the stale
  "repository is planned / vocabulary is local" interface note is corrected to
  the contracted vocabulary and the existing device registry.
- `scenarios/ore_sorting/scenario.yaml`: provenance records this decision; the
  `jcheng-devices` consumer role no longer claims that no device profile
  exists.
- `ACCEPTANCE.md`: the device-compatibility row no longer claims that no device
  profile exists and no longer treats ArmPi as the only risk target.
- No schema, threshold, metric, task condition or evaluation declaration
  changes. The scenario version stays `0.1.0`; the regenerated content hash is
  the only identity change, and the snapshot in
  [source of truth](SOURCE_OF_TRUTH.md) is updated with it.

## 5. Unknowns that block a compatibility claim

| Item | State | Owner |
|---|---|---|
| PiPER X reach envelope | Not measured; the profile claims none | `jcheng-devices` (P2) |
| PiPER X payload and repeatability | Not measured | `jcheng-devices` (P2) |
| PiPER X joint limits vs vendor datasheet | Copied from the simulation profile; not reviewed | `jcheng-devices` |
| End-effector aperture and force | Gripper profile not registered; the pivot plans a separate profile with a 0–0.1 m stroke | `jcheng-devices` |
| Camera mount and calibration | Fixed external camera; wrist camera optional and deferred; not calibrated for the cell | `jcheng-perception` (P6) |
| Task thresholds | `design_target`; no measurement | `jcheng-scenarios` |

No row in this table may be reported as `satisfied`. An undeclared device fact
is `unknown`, never compatible ([capability matching](CAPABILITY_MATCHING.md) §5).

## 6. Follow-ups owned elsewhere

| Owner | Follow-up |
|---|---|
| `jcheng-perception` | The ore scene documents now record the pivot and mark the S6 5-DoF assumption as ArmPi-specific (2026-11-28). Remaining: re-derive S6 for six joints; replace the bus-servo wrist TF and hand-eye with a CAN joint source and a new calibration. S1 and S3 stay as they are. |
| `jcheng-devices` | Review PiPER X limits against the vendor datasheet; add measured reach and payload only with a source; register the gripper profile. |
| `jcheng-system` | P2 read-only and P3 supervised execution own the motion path. No scenario constraint becomes a safety mechanism. |
| `jcheng-research` | If the ecosystem needs an investigation-grade record, use its 13-section protocol. This document is a SCEN-layer decision record, not a research report. |
| `jcheng-manipulation` and ArmPi evidence | Unchanged and frozen. |

## 7. Non-claims

- No device is declared compatible with `ore_sorting`.
- No vendor datasheet was verified by this change. The profile's own
  `unverified` status is carried forward, not upgraded.
- No measurement, calibration, motion or hardware session was performed.
- No schema or cross-repository contract change; the SCEN schemas remain
  repository-local v1 documents.
- A later decision may supersede this record. It cannot turn ArmPi evidence
  into PiPER X evidence.

## Related

- [Capability matching](CAPABILITY_MATCHING.md)
- [Source of truth](SOURCE_OF_TRUTH.md)
- [Scenario model](SCENARIO_MODEL.md)
- [SCEN layer](SCEN_LAYER.md)
- [Reference capability requirements](../scenarios/ore_sorting/capability-requirements.yaml)
- [Acceptance](../ACCEPTANCE.md)
- `jcheng-design` platform pivot (local checkout, `docs/ecosystem/17-platform-pivot.md`)
- [`jcheng-devices` PiPER X profile](https://github.com/JCHENG-Robotics/jcheng-devices/blob/main/registry/devices/agilex.piper-x.yaml)
