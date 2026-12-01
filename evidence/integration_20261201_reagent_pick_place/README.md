# Laboratory pick/place task record — 2026-12-01

> **Status: cross-repository task/implementation record.** It links the
> laboratory scenario `reagent_transfer` to the 2026-12-01 PiPER fixed-cell
> tray pick/place work. It is **not a scenario result**, not a device
> compatibility claim and not L2–L5 evidence in this repository. The seven
> `reagent_transfer` declarations, the registry, the scenario content hash and
> every consumer state are unchanged; the scenario remains `Unverified`.

## Why this record is outside the scenario directory

The v1 scenario model admits exactly seven YAML documents in
`scenarios/reagent_transfer/` and forbids results, execution plans and device
claims there. This record therefore lives in the repository-level `evidence/`
area and references the scenario by ID instead of changing its declarations.

## Task

- Laboratory bench instance: a 128 x 86 mm translucent reagent tray grasped
  across its 86 mm side and placed into a printed 128 x 86 mm frame on the
  fixed PiPER X cell.
- Hardware: **one** supervised trial on 2026-12-01 (one grasp, one transport,
  one seat, one release). Not a repeatability, force, slip or metrology claim.
- Offline: a reusable known-rectangle detector reproduces the tray pose on the
  recorded top-camera frame; the MVE consumes that target JSON and plans the
  seven-segment pick/place chain against a fake gateway.

## Cross-repository evidence

These links point at the owning repositories; this repository does not copy,
re-evaluate or promote their results.

- Hardware single trial (system):
  https://github.com/JCHENG-Robotics/jcheng-system/blob/main/deploy/piper-cell/evidence/20261201_pick_place/README.md
- Offline seven-segment dry-run (system, branch):
  https://github.com/JCHENG-Robotics/jcheng-system/blob/feat/pick-place-target-main-20261201/deploy/piper-cell/evidence/20261201_pick_place_offline/README.md
- Known-rectangle detector offline validation (perception, branch):
  https://github.com/JCHENG-Robotics/jcheng-perception/blob/feat/known-rectangle-20261201/evidence/box_detector_20261201/README.md
- Cell/top-camera calibration (perception, main):
  https://github.com/JCHENG-Robotics/jcheng-perception/blob/main/evidence/calibration_20261130_cell_frame/README.md

## Scenario mapping (honest boundary)

`reagent_transfer` declares **visible reagent vials** moving between a source
rack and a destination rack. This task used a **tray and a printed frame**, not
vials or racks. It is a laboratory-bench adjacent instance, not compliance with
the declared task. Consequently:

- `reagent_transfer` stays `Unverified` and `In progress`.
- All five consumers stay `Not started`; no integration is claimed.
- No evaluation metric, threshold, success rate or benchmark result is added.
- The scenario content hash is not changed by this record.

## Commands

```bash
PYTHONPATH=src python3 -m pytest -q > evidence/integration_20261201_reagent_pick_place/pytest.txt
bash scripts/check_repo_gate.sh > evidence/integration_20261201_reagent_pick_place/gate.txt
```

The captured outputs are `pytest.txt` and `gate.txt`. They are command output,
not hand-written results.

## Limitations

- One supervised hardware trial; no repeatability, force, slip or metrology.
- The detector is a seeded local refinement, not a global segmentation model;
  no live camera or ROS node was used in this record.
- No vial, rack, liquid handling or scenario metric was measured.
- The linked system branch is a work branch; the hardware evidence on `main`
  is the authoritative record.
