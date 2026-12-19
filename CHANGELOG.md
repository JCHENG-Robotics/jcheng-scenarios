# Changelog

All notable changes to this project are documented here. Format based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this project follows
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Draft scenario `fixed_cell_transfer` (0.1.0): declarative single-part
  fixed-cell transfer with locating-fixture seating, release and retreat.
  Device-agnostic; all parameters and thresholds remain unverified design
  declarations and site identifiers are unconfirmed ([#16](https://github.com/JCHENG-Robotics/jcheng-scenarios/pull/16), 2026-12-17).
- Documentation sync (2026-12-17): README, roadmap and acceptance record the
  draft scenario; catalog validation reports 4 scenarios, 24 profiles, 0 errors
  and the local suite is 168 tests. No consumer integration or evaluation
  exists; the scenario stays In progress / Unverified.

## [0.1.1] — 2026-12-03

### Fixed

- `capability.yaml` declared `system_api: ">=0.2,<0.4"`, which excludes the
  current system API version `0.1.0`. Corrected to `>=0.1,<0.2` (REVR-01 C-01).
  No scenario declaration, schema, content hash or runtime behaviour changed.

### Added

- Laboratory pick/place task record (2026-12-01):
  `evidence/integration_20261201_reagent_pick_place/` links the PiPER
  fixed-cell tray pick/place work to `reagent_transfer` and to the owning
  system/perception evidence. It is a cross-repository task record, not a
  scenario result: the seven declarations, registry, content hash and all
  consumer states are unchanged, and the scenario remains `Unverified`.

### Changed

- CI targets Python 3.12 only, matching the Jazzy/Ubuntu 24.04 default
  toolchain.
- `ore_sorting` provenance, requirement rationales and acceptance wording no
  longer cite the ArmPi Ultra as the target; the stale "no device profile /
  local vocabulary" statements now describe the contracted vocabulary and the
  existing candidate profiles. The scenario stays device-agnostic and no
  threshold changes because of the pivot.
- The scenario content hash was regenerated after the declaration cleanup; the
  snapshot in `docs/SOURCE_OF_TRUTH.md` follows it.

### Added

- `docs/PLATFORM_PIVOT_20261128.md` applies the approved ecosystem platform
  pivot (ArmPi Ultra `Frozen`, six-axis PiPER X research target) to the ore
  scenario, with the per-stage disposition, the blocking unknowns and the
  follow-ups owned by other repositories. No compatibility or hardware claim is
  made.
- A scenario content test keeps `ore_sorting` device-agnostic: no ArmPi,
  Hiwonder, AgileX or PiPER identifier may appear in the scenario declarations.
- `reagent_transfer` laboratory scenario: seven declaration documents for
  moving visible reagent vials from a source rack to a destination rack,
  upright and inside declared slots. It adds a laboratory domain, rack
  environment, visible-vial semantics, task conditions, abstract capability
  requirements, risks and evaluation metrics. Every value is a design target;
  no bench, vial, dataset or device exists.
- `merchandise_organizing` retail scenario: seven declaration documents for
  moving visible products from a staging cart to declared shelf slots with the
  front face outward. It adds a retail domain, shelf environment, product
  semantics, task conditions, abstract capability requirements, risks and
  evaluation metrics. Every value is a design target; no shelf, product,
  planogram, dataset or device exists.
- The registry now lists three admitted scenarios. `tests/test_catalog_scenarios.py`
  applies the declaration rules (status vocabulary, no core measurement keys,
  no device identifiers, unset thresholds, no execution plan, safety boundary)
  to every scenario, and the existing count/registry tests cover the expansion.
- `docs/SOURCE_OF_TRUTH.md` records all three scenario identities and content
  hashes; `README.md`, `README.zh-CN.md`, `scenarios/README.md`, `ROADMAP.md`
  and `ACCEPTANCE.md` describe the three-scenario catalog.

### Changed

- The catalog expansion is declaration-only: no schema, contract, runtime,
  device, DDS, execution or motion change. The repository version stays
  `0.1.0` and every scenario remains `In progress` / `Unverified`.
- The scenario content hashes were recomputed for `ore_sorting` and recorded
  for the two new scenarios; the requirements artifact hashes are generated,
  never hand-edited.

- MIG-02 scenario source of truth: `hashing.py` computes a canonical
  `sha256:` content hash over the scenario profile and its referenced
  declaration documents, with sorted mappings, preserved list order and
  generation timestamps excluded.
- `requirements.py` generates the `jcheng.scenario_requirements.v1` document
  (`scenario_id`, `scenario_version`, artifact `content_hash`, versioned
  `task_id`/`evaluation_id`, capabilities, task constraints and provenance).
  The artifact self-hash matches the offline consumer contract; the canonical
  scenario content hash is recorded in `provenance.scenario_content_hash`.
  Missing, duplicate or inconsistent source documents abort generation.
- `compatibility.py` provides an offline, read-only capability check with
  explicit `UNKNOWN_CAPABILITY`, `MISSING_REQUIRED_CAPABILITY`,
  `INCOMPATIBLE_PARAMETER`, `INCOMPATIBLE_VERSION`, `INCOMPATIBLE_CONTENT_HASH`
  and `INCOMPATIBLE_SCENARIO` errors, optional-capability warnings and no
  deployment claim (`deployable: false`).
- CLI subcommands `requirements` (with `--json` and `--output PATH`) and
  `compatibility` (with `--device-capabilities PATH` and `--json`).
- `docs/SOURCE_OF_TRUTH.md` records the scenario/task/evaluation identifiers,
  versions, hash, consumer contracts and the system/perception safety boundary.
- Tests for hash stability and semantic scope, requirements fields and
  inconsistency rejection, compatibility pass/unknown/missing/parameter/version
  outcomes and malformed-input rejection.
- `SCHEMA_OWNERSHIP.md`: every repository-local Schema now declares its owner,
  version, status (`repo-local`), consumers and promotion trigger. The contract
  test fails when a Schema file is not declared.
- CI now runs on the organization merge queue (`merge_group`) and pins
  `actions/setup-python` to a full commit SHA.

### Changed

- README, README.zh-CN and the repository gate describe and exercise the
  requirements/compatibility commands and link the source-of-truth document.
- `capability.yaml` now uses the canonical `capability-manifest.v1` shape
  (`schema_version`, `contract`, `safety`, `hardware_access`, `runtime`) instead
  of a custom offline profile. Because the repository is offline, `class` is
  `offline`, `scopes` and `runtime` are empty, and `requires_lease: true` is a
  schema-required vacuous value, not a lease request. The contract test pins the
  exact shape, interfaces range and contract hash.
- README, README.zh-CN and `docs/ARCHITECTURE.md` describe the canonical manifest
  and link the ecosystem boundary specification.

## [0.1.0] — 2026-11-27

Tag `v0.1.0`. No `jcheng-interfaces` contract is pinned; the SCEN schemas are
repository-local v1 documents.

### Added

- SCEN-layer repository admission: `capability.yaml`, four-document set,
  repository gate, CODEOWNERS and CI. The catalog is outside the runtime
  dependency graph and has no hardware, DDS or motion path.
- Scenario registry with unique IDs, version agreement and a root-containment
  check (`registry.yaml`).
- Repository-local JSON Schemas v1 for the registry, scenario profile,
  environment, semantics, task, capability requirements, operational
  constraints and evaluation specification (`schemas/`).
- Strict YAML loader that rejects duplicate mapping keys, plus an offline
  validator that checks file references, cross-profile references, duplicate
  IDs, finite numbers and threshold consistency (`src/jcheng_scenarios/`).
- `jcheng-scenarios` CLI with `validate`, `list` and `show`, including a
  deterministic `--json` report.
- `ore_sorting` reference scenario: environment, semantic vocabulary, task
  conditions, abstract capability requirements, operational risks and
  evaluation metrics. All parameters are design declarations and all
  verification fields are `Unverified`.
- Asset audit of the existing ore-scene material in `jcheng-perception`, with
  ownership and migration recommendations. No file was moved.
- Dependency, license and SCEN-layer design documents (`docs/`).
