# Catalog expansion validation — 2026-11-29

> Status: **offline validation only**. This record covers the addition of the
> `reagent_transfer` and `merchandise_organizing` scenarios to the declarative
> catalog. It is L0/L1 evidence, not a scenario result, device match,
> compatibility claim or hardware validation.

## Scope

- Two new scenario directories with seven declaration documents each.
- `registry.yaml` now lists three scenarios at version `0.1.0`.
- The count, registry, schema, CLI, content and documentation tests were
  updated for three scenarios and 18 profiles.
- A new `tests/test_catalog_scenarios.py` applies the declaration rules to
  every admitted scenario: status vocabulary, no core measurement keys, no
  device identifiers in the new scenarios, unset metric thresholds, no
  execution plan, design provenance, task references and the safety boundary.
- No schema, contract, runtime, device, DDS, task executor, intent or motion
  path was added.

## Environment

- Host: operator laptop, Python 3 from the workspace toolchain.
- Dependencies: PyYAML, jsonschema and pytest from the repository's test extra.
- No ROS distribution, DDS middleware, GPU, robot or device was used.

## Commands

```bash
PYTHONPATH=src python3 -m jcheng_scenarios validate --root .
python3 -m pytest -q
bash scripts/check_repo_gate.sh
```

## Results

The captured command outputs are `validate.txt`, `pytest.txt` and `gate.txt` in
this directory. They are the only result files; nothing here is hand-written.

## Limitations

- All parameters and metrics in the two new scenarios are `design_target` and
  `Unverified`; no bench, shelf, product, vial, dataset or device was measured.
- No consumer repository loads either scenario; device matching, evaluation and
  hardware execution are `Not started` or `Not applicable`.
- The scenario content hashes are identity aids, not signatures or approvals.
- The catalog remains Experimental and v0.1.0; the expansion is declaration-only.
