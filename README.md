# jcheng-scenarios

**English** | [简体中文](README.zh-CN.md)

Declarative scenario catalog for the JCHENG Robotics ecosystem. It records
what a robotic application scenario is — environment, semantics, task
conditions, capability requirements, operational constraints and evaluation
metrics — as versioned YAML validated against repository-local JSON Schemas.
It is a SCEN-layer repository outside the runtime dependency graph: it has no
ROS node, no DDS domain, no device access, no task executor and no path to
motion.

> **Current Hardware Focus (2027-01-01):** Target platforms are **AgileX NERO** and **PiPER X** only. Non-cell / ArmPi / AR5 scenarios remain frozen declarations.
>
> Status: **Experimental** as of 2026-12-17, v0.1.1. Four registered scenarios
> exist: `ore_sorting`, `reagent_transfer`, `merchandise_organizing` and the
> draft `fixed_cell_transfer` 0.1.0 (In progress, Unverified). The
> scenario catalog version stays `0.1.0` (`CATALOG_VERSION`) and is decoupled
> from the repository version. Every parameter is a design declaration, not a
> measurement. No scenario is matched
> to a verified device profile, loaded by another repository or evaluated. A
> 2026-12-01 lab-bench tray pick/place task record is linked to
> `reagent_transfer` from `evidence/integration_20261201_reagent_pick_place/`;
> it is external cross-repository evidence, not a scenario result, and it
> changes no declaration or consumer state. The 2026-12-17
> `fixed_cell_transfer` draft declares a locating-fixture single-part transfer
> only; its parameters and thresholds are unverified design declarations and
> site identifiers remain unconfirmed.
> English canonical; the Chinese README is a translation.

## Scope and boundary

| Item | This repository |
|---|---|
| Layer | SCEN — outside the L0–L4 runtime dependency graph (see [`.github` `docs/repo-taxonomy.md`](https://github.com/JCHENG-Robotics/.github/blob/main/docs/repo-taxonomy.md)) |
| Inputs | `registry.yaml`, one `scenario.yaml` per scenario, six referenced sub-profiles, the JSON Schemas under `schemas/` |
| Outputs | A validated catalog, a deterministic text/JSON validation report, a generated `jcheng.scenario_requirements.v1` JSON document, a read-only compatibility report and a process exit code |
| Hardware access | `none` (`capability.yaml`) |
| Owned devices | None. No `/dev/*`, serial, CAN, GPIO or camera device. |
| Motion authority | `none`; no lease, no control path and no runtime surface |
| Forbidden | DDS or ROS 2 nodes, device access, task execution, control or intent publication, duplicating applications/simulation/benchmark runtime behaviour, fabricated parameters or results |

This repository is **not** a runtime capability. No product repository imports
it, it is not in `ecosystem.lock.yaml`, and it has no path to the robot. It is a
knowledge artifact: files in, validated declarations out.

## What v0.1.0 defines

| Component | Purpose |
|---|---|
| Scenario registry | Stable scenario IDs, versions, paths and delivery/verification state |
| Scenario profile | Top-level metadata, provenance, consumer list and boundary statements |
| Environment profile | Frames, stations, zones, lighting, surfaces and physical constraints |
| Semantic profile | Domain classes, observable attributes, relations and forbidden inferences |
| Task specification | Goal, preconditions, success conditions, failure conditions and out-of-scope items |
| Capability requirements | Abstract device, algorithm and interface requirements; no device claim |
| Operational constraints | Business, environmental and risk constraints plus the safety boundary |
| Evaluation specification | Metrics, test levels, data-source classes and reporting ownership |

The source-of-truth identifiers, content hash, generated requirements document
and compatibility rules are in [docs/SOURCE_OF_TRUTH.md](docs/SOURCE_OF_TRUTH.md).

The full field model is in [docs/SCENARIO_MODEL.md](docs/SCENARIO_MODEL.md).
The layer boundaries and consumers are in [docs/SCEN_LAYER.md](docs/SCEN_LAYER.md).

## Repository layout

```text
jcheng-scenarios/
├── capability.yaml            # canonical v1 manifest: offline class, no hardware
├── registry.yaml              # scenario registry (four entries)
├── SCHEMA_OWNERSHIP.md        # schema owner, status, consumers, promotion triggers
├── schemas/                   # eight versioned JSON Schemas
├── scenarios/
│   ├── README.md              # catalog rules and candidate policy
│   ├── ore_sorting/           # reference scenario (7 YAML documents)
│   ├── reagent_transfer/      # laboratory transfer scenario (7 YAML documents)
│   ├── merchandise_organizing/ # retail shelf scenario (7 YAML documents)
│   └── fixed_cell_transfer/   # draft fixed-cell transfer scenario (7 YAML documents)
├── src/jcheng_scenarios/      # loader, schema validation, registry, hashing, requirements, compatibility, CLI
├── tests/                     # contract, schema, registry, CLI, content, compatibility, boundary, docs
├── docs/                      # architecture, layer, model, source of truth, audit, dependencies
├── evidence/                  # offline scaffold evidence only
└── scripts/check_repo_gate.sh # required repository gate
```

## Requirements

- Python 3.10 or newer (CI targets 3.12, the Jazzy/Ubuntu 24.04 default
  toolchain).
- PyYAML 6.x and jsonschema 4.x; pytest for tests.
- No ROS distribution, no DDS middleware, no GPU and no robot.

## Quick start

```bash
python3 -m pip install -e '.[test]'
jcheng-scenarios validate --root .
jcheng-scenarios list --root .
jcheng-scenarios show ore_sorting --root .
jcheng-scenarios requirements ore_sorting --root . --output build/requirements.json
jcheng-scenarios compatibility ore_sorting --root . --device-capabilities build/device.json --json
python3 -m pytest -q
bash scripts/check_repo_gate.sh
```

`validate` exits non-zero on the first invalid document and prints every issue
with a code, a repository-relative path and a JSON pointer. `--json` prints a
deterministic report for CI or an evidence archive.

`requirements` writes the flattened consumer document (identifiers, content
hash, capability ids and task constraints). `compatibility` compares it with a
device capability document offline; a pass is never a deployment authorization.

## Validation status

| Claim | Level | Status | Evidence |
|---|---|---|---|
| Repository gate, schema validation and link checks | L0 | Verified | [evidence/20261127_scaffold/gate.txt](evidence/20261127_scaffold/gate.txt); [catalog expansion](evidence/validation_20261129_catalog/gate.txt) |
| Unit, registry, CLI and content tests | L1 | Verified | [evidence/20261127_scaffold/pytest.txt](evidence/20261127_scaffold/pytest.txt); [catalog expansion](evidence/validation_20261129_catalog/pytest.txt) |
| Three admitted scenarios validate (3 scenarios, 18 profiles, 0 errors) | L0 | Verified | [evidence/validation_20261129_catalog/](evidence/validation_20261129_catalog/README.md) |
| Four registered scenarios validate (4 scenarios, 24 profiles, 0 errors) | L0 | Verified (local gate 2026-12-17) | `registry.yaml`; `tests/test_schemas.py`; `scripts/check_repo_gate.sh` |
| Draft `fixed_cell_transfer` 0.1.0 declares a locating-fixture single-part transfer with no device identifiers or results | L1 | Verified (runnable tests 2026-12-17): all parameters remain `Unverified` design declarations, site identifiers unconfirmed | `scenarios/fixed_cell_transfer/`; `tests/test_catalog_scenarios.py` |
| Requirements artifact and offline compatibility matching | L1 | Verified | `tests/test_requirements.py`, `tests/test_compatibility.py` |
| Lab and retail scenario content obeys the declaration rules | L1 | Verified | `tests/test_catalog_scenarios.py`; [catalog expansion](evidence/validation_20261129_catalog/pytest.txt) |
| Scenario loaded by applications, simulation or benchmark | L2–L4 | Not applicable | No integration exists in v0.1.0 |
| Hardware execution or measurement | L5 | Not applicable | No device or motion path |

A schema pass is not a safety certification, a device-compatibility statement
or a task acceptance result. Limits are listed in [ACCEPTANCE.md](ACCEPTANCE.md).

## Related repositories

| Repository | Layer | Relationship |
|---|---|---|
| [`jcheng-interfaces`](https://github.com/JCHENG-Robotics/jcheng-interfaces) | L1 | Cross-repository contracts. The SCEN schemas are local v1 and are not contracts; consuming them elsewhere requires a proposal. |
| [`jcheng-system`](https://github.com/JCHENG-Robotics/jcheng-system) | L2 | Sole motion authority. Scenario constraints never replace its lease, deadman, limits or stop latch. |
| [`jcheng-perception`](https://github.com/JCHENG-Robotics/jcheng-perception) | L3 | Source of the ore scene-understanding research, scene-state schema and evidence referenced by the audit. |
| [`jcheng-applications`](https://github.com/JCHENG-Robotics/jcheng-applications) | L4 | Future task-specification consumer and orchestrator. |
| [`jcheng-simulation`](https://github.com/JCHENG-Robotics/jcheng-simulation) | SIM | Future environment-profile consumer; no asset is generated here. |
| [`jcheng-benchmark`](https://github.com/JCHENG-Robotics/jcheng-benchmark) | BENCH | Future evaluation-specification consumer and report owner. |
| `jcheng-devices` | L3 | Offline device library; candidate profiles are matched against scenario requirements without a compatibility claim. |
| [`.github`](https://github.com/JCHENG-Robotics/.github) | L0 | Governance, documentation standard, repository taxonomy and the [boundary specification](https://github.com/JCHENG-Robotics/.github/blob/main/docs/repo-boundaries.md). |

## License

MIT; see [LICENSE](LICENSE). Third-party dependencies keep their own
licenses; the inventory is in [LICENSE-REVIEW.md](LICENSE-REVIEW.md).

## Related

- [Architecture](docs/ARCHITECTURE.md)
- [Schema ownership](SCHEMA_OWNERSHIP.md)
- [SCEN layer](docs/SCEN_LAYER.md)
- [Scenario model](docs/SCENARIO_MODEL.md)
- [Source of truth](docs/SOURCE_OF_TRUTH.md)
- [Platform pivot: ArmPi frozen, six-axis successor](docs/PLATFORM_PIVOT_20261128.md)
- [Capability matching](docs/CAPABILITY_MATCHING.md)
- [Evaluation model](docs/EVALUATION_MODEL.md)
- [Authoring guide](docs/AUTHORING.md)
- [Asset audit](docs/ASSET_AUDIT_20261127.md)
- [Dependency review](docs/DEPENDENCY_REVIEW.md)
- [Roadmap](ROADMAP.md)
- [Acceptance](ACCEPTANCE.md)
- [Changelog](CHANGELOG.md)
