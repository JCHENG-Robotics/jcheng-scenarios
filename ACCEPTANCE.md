# Acceptance report

> Status: **pass** as of 2026-12-17 for the v0.1.0 evidence set; v0.1.1 reuses
> that evidence.
> Operator: automated ZCode session. Reviewer: pending.
> Scope: repository structure, schema validity, offline catalog validation
> (three admitted scenarios plus the draft `fixed_cell_transfer` 0.1.0),
> hashing, the requirements artifact, offline compatibility matching and the
> 2026-12-01 cross-repository task record for `reagent_transfer` (a record, not
> a scenario result).
> No motion command was sent; the repository has no device, DDS or executor path.

## Draft scenario fixed_cell_transfer (2026-12-17)

The draft device-agnostic `fixed_cell_transfer` scenario 0.1.0 ([#16](https://github.com/JCHENG-Robotics/jcheng-scenarios/pull/16), 2026-12-17) adds seven declaration documents for a single-part fixed-cell transfer with locating-fixture seating, release and retreat, plus its registry entry, `docs/SOURCE_OF_TRUTH.md` content hash and catalog tests. Its delivery is `In progress` and verification `Unverified`; all parameters and thresholds remain unverified design declarations, site identifiers are unconfirmed and no consumer integration or evaluation exists. Local gate on 2026-12-17: validated 4 scenarios, 24 profiles, 0 errors; 168 tests pass.

## 1. Gates

| Gate | Command | Level | Result | Evidence |
|---|---|---|---|---|
| Repository gate | `bash scripts/check_repo_gate.sh` | L0 | pass | [evidence/validation_20261129_catalog/gate.txt](evidence/validation_20261129_catalog/gate.txt) |
| Catalog validation | `jcheng-scenarios validate --root .` | L0 | pass | [evidence/validation_20261129_catalog/validate.txt](evidence/validation_20261129_catalog/validate.txt) |
| No-hardware / no-DDS boundary | `python3 -m pytest -q tests/test_no_hardware.py` | L0 | pass | [evidence/validation_20261129_catalog/pytest.txt](evidence/validation_20261129_catalog/pytest.txt) |
| Unit and registry tests | `python3 -m pytest -q` | L1 | pass — 168 tests (local run 2026-12-17) | `tests/` |
| Catalog validation (four registered scenarios) | `jcheng-scenarios validate --root .` | L0 | pass — 4 scenarios, 24 profiles, 0 errors (local run 2026-12-17) | `registry.yaml`; `scenarios/fixed_cell_transfer/` |
| Requirements / compatibility | `jcheng-scenarios requirements`; `compatibility` | L1 | pass | `tests/test_requirements.py`, `tests/test_compatibility.py` |
| Documentation links | `python3 -m pytest -q tests/test_docs.py` | L0 | pass | [evidence/20261127_scaffold/pytest.txt](evidence/20261127_scaffold/pytest.txt) |
| Mock integration | Not applicable | L2 | Not applicable | No consumer exists in v0.1.0 |
| Mock end-to-end | Not applicable | L3 | Not applicable | No runtime exists in v0.1.0 |
| Replay | Not applicable | L4 | Not applicable | No recorded scenario run exists |
| Hardware | Not applicable | L5 | Not applicable | No device or motion path |

## 2. Verified claims

| Claim | Level | Evidence |
|---|---|---|
| The repository ships the required admission and documentation files. | L0 | `tests/test_contract.py`, gate output |
| Every shipped JSON Schema is a valid Draft 2020-12 schema with local references only. | L0 | `tests/test_schemas.py` |
| The registry and the three admitted scenarios validate with zero errors (3 scenarios, 18 profiles). | L0 | `tests/test_schemas.py`, `jcheng-scenarios validate` |
| The registry and the four registered scenarios validate with zero errors (4 scenarios, 24 profiles), and the draft `fixed_cell_transfer` profiles name no device and contain no measured result. | L0/L1 | `tests/test_schemas.py`, `tests/test_catalog_scenarios.py`, `jcheng-scenarios validate` (local run 2026-12-17) |
| Duplicate IDs, missing profile files, version mismatches, unknown cross-references and non-finite numbers fail closed. | L1 | `tests/test_registry.py` |
| The CLI returns deterministic exit codes and a machine-readable report. | L1 | `tests/test_cli.py` |
| The catalog contains no hardware, DDS, device or execution tokens in code or scenario data. | L0 | `tests/test_no_hardware.py` |
| Scenario content declares no measurements, thresholds or compatibility results. | L1 | `tests/test_scenario_content.py`, `tests/test_catalog_scenarios.py` |
| The scenario content hash is canonical and excludes generation timestamps. | L1 | `tests/test_hashing.py`; `docs/SOURCE_OF_TRUTH.md` |
| The requirements artifact carries the identifiers, content hash, capabilities and task constraints, and rejects inconsistent source documents. | L1 | `tests/test_requirements.py` |
| Offline compatibility matching reports unknown, missing, parameter, version and hash mismatches as errors and never marks a scenario deployable. | L1 | `tests/test_compatibility.py` |
| Root and `docs/` relative links resolve. | L0 | `tests/test_docs.py` |
| The 2026-12-01 lab-bench tray pick/place task record points to the owning system/perception evidence and leaves `reagent_transfer` `Unverified` with an unchanged content hash. | L0 | `evidence/integration_20261201_reagent_pick_place/README.md`, `pytest.txt`, `gate.txt` |

## 3. Not verified

| Item | Reason | Risk |
|---|---|---|
| Device compatibility | `jcheng-devices` registers candidate profiles and the vocabulary is `contracted`, but no profile is verified for any scenario; the offline matcher only reports unknown/satisfied/unsatisfied against a supplied capability document. | A requirement may be unsatisfiable on any candidate arm; the ArmPi Ultra platform is `Frozen` (see [platform pivot](docs/PLATFORM_PIVOT_20261128.md)) and the six-axis successor is `unverified`. No device claim is made. |
| Lab pick/place as scenario compliance | The recorded task used a tray and printed frame, not the declared vials/racks; it is one supervised trial, not a repeatability or metrology result. | Do not read the task record as `reagent_transfer` acceptance or as L2–L5 evidence in this repository. |
| Environment dimensions | All values are `design_target`; no workcell was measured. | A real cell may not fit the declared stations or reach. |
| Task feasibility | No orchestration or motion path has consumed the task specification. | Preconditions may be incomplete or unimplementable. |
| Evaluation metrics and thresholds | No dataset, baseline or operator-accepted target exists. | No success claim can be made. |
| Consumer integration | Applications, simulation and benchmark integrations are `Not started`. | The schemas may change before the first consumer. |
| Hardware behaviour | No device access or supervised run exists. | Nothing here is a hardware validation. |
| `fixed_cell_transfer` parameters and thresholds | Draft design declarations; tolerances, geometry, site identifiers and evaluation targets are unconfirmed | The draft cannot be used as a calibrated cell specification or acceptance criterion. |
| Safety | Scenario constraints are not a safety mechanism. | `jcheng-system` remains the only authority; the platform has no e-stop, brake or self-collision model. |

## 4. Limitations

- A schema pass is not a safety certification, a device-compatibility statement
  or a task acceptance result.
- `ore_sorting`, `reagent_transfer` and `merchandise_organizing` are design
  declarations, not customer workcells or measured production scenarios.
- `fixed_cell_transfer` 0.1.0 is a draft declarative scenario: its parameters
  and thresholds are unverified design declarations, site identifiers remain
  unconfirmed, and no consumer or evaluation uses it.
- The 2026-12-01 cross-repository tray pick/place record links `reagent_transfer`
  to the PiPER work, but it is a task/implementation record: the scenario
  declarations, content hash and consumer states are unchanged, and
  `reagent_transfer` remains `Unverified` and `In progress`.
- The semantic profiles deliberately forbid the true-measurement fields
  (`true_centroid`, `full_extent`, `volume`, `mass`, `material_composition`) and
  scenario-specific identity/value fields. Their absence is a design rule, not
  an omission.
- Synthetic, public, mock, simulation and replay results are never hardware
  validation. This release has none of them.
- The repository is Experimental and has no released contract. The SCEN schemas
  are local v1 documents.

## 5. Sign-off

| Role | Name | Date | Result |
|---|---|---|---|
| Operator | automated ZCode session | 2026-11-30 | pass at L0/L1 |
| Reviewer | pending | — | pending |

## 6. Machine-readable report

`jcheng-scenarios validate --root . --json` emits a deterministic catalog
validation report. It is **not** an `acceptance-report.v1` document and is not
published as one: no cross-repository acceptance-report contract is consumed in
v0.1.0.

## Related

- [README](README.md)
- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Evidence](evidence/README.md)
- [`jcheng-system` safety](https://github.com/JCHENG-Robotics/jcheng-system/blob/main/docs/SAFETY.md)
- [`.github` acceptance](https://github.com/JCHENG-Robotics/.github/blob/main/ACCEPTANCE.md)
