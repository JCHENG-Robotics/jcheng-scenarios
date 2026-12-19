# jcheng-scenarios roadmap

> Status: **v0.1.1** as of 2026-12-17; catalog version `0.1.0`. The registry,
> eight schemas and the offline validator are complete for the three admitted
> scenarios plus the draft `fixed_cell_transfer` 0.1.0 (In progress,
> Unverified); canonical
> hashing, the requirements artifact and offline compatibility matching pass.
> Nothing is integrated with another repository and no scenario has been
> evaluated; the 2026-12-01 lab pick/place task record only links external
> system/perception evidence to `reagent_transfer`.

## Current state

| Item | State | Verification | Evidence |
|---|---|---|---|
| Repository admission, four-document set and repository gate | Complete | Verified (L0) | [evidence/20261127_scaffold/](evidence/20261127_scaffold/README.md) |
| Scenario registry with unique IDs and version agreement | Complete | Verified (L0/L1) | `registry.yaml`, `tests/test_registry.py` |
| Eight versioned JSON Schemas | Complete | Verified (L0/L1) | `schemas/`, `tests/test_schemas.py` |
| Offline validation CLI (`validate`, `list`, `show`) | Complete | Verified (L1) | `src/jcheng_scenarios/`, `tests/test_cli.py` |
| Canonical scenario content hash and requirements artifact | Complete (2026-11-28) | Verified (L1) | `hashing.py`, `requirements.py`; `tests/test_hashing.py`, `tests/test_requirements.py` |
| Offline requirements/device-capability compatibility report | Complete (2026-11-28) | Verified (L1); no verified device profile | `compatibility.py`; `tests/test_compatibility.py` |
| `ore_sorting` reference scenario (7 YAML documents) | In progress | Unverified | [scenarios/ore_sorting/](scenarios/ore_sorting/scenario.yaml) |
| `reagent_transfer` laboratory scenario (7 YAML documents) | In progress | Unverified | [scenarios/reagent_transfer/](scenarios/reagent_transfer/scenario.yaml); linked task record [evidence/integration_20261201_reagent_pick_place/](evidence/integration_20261201_reagent_pick_place/README.md) |
| `merchandise_organizing` retail scenario (7 YAML documents) | In progress | Unverified | [scenarios/merchandise_organizing/](scenarios/merchandise_organizing/scenario.yaml) |
| `fixed_cell_transfer` draft scenario (0.1.0, 7 YAML documents) | In progress | Unverified | [scenarios/fixed_cell_transfer/](scenarios/fixed_cell_transfer/scenario.yaml); parameters/thresholds are unverified design declarations and site identifiers are unconfirmed |
| Applications / simulation / benchmark integration | Not started | Unverified | `scenario.yaml` consumer rows |
| Evaluation thresholds or results | Not started | Unverified | `evaluation.yaml` metrics are `not_set` |
| Hardware validation | Not started | Unverified | No device or motion path |

## Milestones

| Milestone | Scope | State | Exit criterion | Evidence |
|---|---|---|---|---|
| M0 | Repository admission, SCEN layer statement, four-document set, gate and CI | Complete | `bash scripts/check_repo_gate.sh` passes locally and in CI | [evidence/20261127_scaffold/](evidence/20261127_scaffold/README.md) |
| M1 (v0.1.x) | Scenario registry, scenario/environment/semantic/task/capability/operational/evaluation schemas, offline validator, three admitted scenarios plus the draft `fixed_cell_transfer` | Complete | Four registered scenarios validate with zero errors (24 profiles); negative fixtures fail closed | `tests/`, `registry.yaml` |
| M2 (v0.2.x) | Domain semantic modeling: richer ontology, task variables, environment assets as declarations, constraint taxonomy | In progress | Three scenarios reuse the vocabulary without a schema or runtime change; the richer ontology and task variables remain open | `tests/test_catalog_scenarios.py`, `registry.yaml` |
| M3 (v0.3.x) | Capability requirements matched offline against versioned device profiles | In progress — the `contracted` vocabulary and an offline matcher exist; the cross-repository device-profile schema and a compatibility matrix remain | Matching report lists satisfied, unsatisfied and unknown requirements; no device is claimed compatible without evidence | `compatibility.py`; `tests/test_compatibility.py`; [CAPABILITY_MATCHING.md](docs/CAPABILITY_MATCHING.md) |
| M4 (v0.4.x) | Controlled integration with Applications, Simulation and Benchmark | Planned | Each consumer reads a pinned scenario version through an accepted contract or a documented local adapter; no runtime executor appears here | — |
| M5 (v0.5.x) | Cross-device and cross-scenario task reuse; supervised real-robot experiments | Planned | Reuse is demonstrated across at least two device profiles; hardware evidence is per-session authorized and linked | — |
| v1.0.0 | Stable contracts, repeatable validation and an extensible scenario specification system | Not started | Schema and vocabulary contracts are versioned and accepted; migration policy and compatibility matrix exist | — |

## Candidate scenarios

Candidates are recorded, **not built**. An empty scenario directory is not an
admission: a candidate becomes a real scenario only when its profiles can be
authored with traceable provenance and reviewed.

| Candidate | Domain | State | Rule |
|---|---|---|---|
| `shopping_mall` | Retail / service | Not started | No directory until M2 accepts the semantic vocabulary |
| `warehouse` | Logistics | Not started | No directory until M2 accepts the task and environment model |
| `manufacturing` | Industrial assembly | Not started | No directory until M3 defines device-capability matching |

Four scenarios are registered in v0.1.0: `ore_sorting`, `reagent_transfer`,
`merchandise_organizing` and the draft `fixed_cell_transfer` 0.1.0.
`shopping_mall`, `warehouse` and `manufacturing` remain candidates.

## Next

1. **M2 (v0.2.x) — domain semantic modeling.** Refine the ontology, task
   variables and constraint taxonomy using the three admitted scenarios and the
   `jcheng-perception` scene-understanding terminology. Prerequisites: an
   accepted [asset audit](docs/ASSET_AUDIT_20261127.md), no contract change in
   `jcheng-interfaces`, and a reviewer for the vocabulary.
2. **M3 (v0.3.x) — device capability matching.** The offline matcher and the
   `contracted` vocabulary exist; the remaining work is the cross-repository
   device-profile schema, the `jcheng-devices` vocabulary alignment and a
   compatibility matrix. Prerequisites: a device-profile schema proposal and an
   accepted vocabulary version. The ArmPi Ultra platform was frozen on
   2026-11-28 and the candidate six-axis successor profile is `unverified`:
   until reach, payload, end-effector and camera facts are measured, a match
   report must keep those requirements `unknown`, never `satisfied`
   ([platform pivot](docs/PLATFORM_PIVOT_20261128.md)).

## Out of scope

- A standalone runtime task executor. Orchestration belongs to `jcheng-applications`.
- DDS, ROS 2 nodes, device access or control-intent publication.
- Motion commands, leases or safety enforcement. `jcheng-system` is the sole authority.
- Reimplementing simulation plants, benchmark runners or perception algorithms.
- Replacing runtime safety with scenario constraints.
- Cross-repository circular dependencies or repository imports.
- Fabricated parameters, experiment results or device compatibility.
- Cross-repository contract changes without a `jcheng-interfaces` proposal.

## Dependencies

| Dependency | Version / state | Note |
|---|---|---|
| Repository-local SCEN schemas | v1 (2026-11-27) | Not a `jcheng-interfaces` contract; no contract hash |
| `jcheng-interfaces` | Not consumed | A consumer in another repository requires a proposal first |
| `jcheng-system` API | Not consumed | Runtime authority; this repository never calls it |
| `jcheng-devices` | Planned | Capability vocabulary is `contracted` (offline artifact contract 1.0.0); device profiles are candidates |
| Python | >= 3.10 | CI targets 3.12 (Jazzy/Ubuntu 24.04) |
| PyYAML / jsonschema / pytest | 6.x / 4.x / 7.4+ | MIT; test-only pytest |

## Related

- [README](README.md)
- [SCEN layer](docs/SCEN_LAYER.md)
- [Scenario model](docs/SCENARIO_MODEL.md)
- [Acceptance](ACCEPTANCE.md)
- [Changelog](CHANGELOG.md)
- [`.github` roadmap](https://github.com/JCHENG-Robotics/.github/blob/main/ROADMAP.md)
