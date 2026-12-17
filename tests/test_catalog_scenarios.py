"""Content rules applied to every admitted scenario.

The reference-scenario test (`test_scenario_content.py`) pins the ore-specific
fields. This module applies the same declaration rules to the whole catalog so
a newly admitted scenario cannot bypass them.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterator

import pytest
import yaml

from jcheng_scenarios.loader import load_yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = yaml.safe_load((ROOT / "registry.yaml").read_text(encoding="utf-8"))
SCENARIO_IDS = [entry["id"] for entry in REGISTRY["scenarios"]]
NEW_SCENARIO_IDS = ("reagent_transfer", "merchandise_organizing", "fixed_cell_transfer")
DELIVERY = {"Complete", "In progress", "Planned", "Not started"}
VERIFICATION = {"Verified", "Partially verified", "Unverified", "Inconclusive"}
PROFILE_FILES = (
    "scenario.yaml",
    "environment.yaml",
    "semantics.yaml",
    "task.yaml",
    "capability-requirements.yaml",
    "operational-constraints.yaml",
    "evaluation.yaml",
)
SUB_PROFILE_IDS = {
    "environment.yaml": "environment",
    "semantics.yaml": "semantics",
    "task.yaml": "task",
    "capability-requirements.yaml": "capability_requirements",
    "operational-constraints.yaml": "operational_constraints",
    "evaluation.yaml": "evaluation",
}
CORE_FORBIDDEN = {
    "true_centroid",
    "true_center",
    "full_extent",
    "volume",
    "mass",
    "material_composition",
}


def _walk(value: Any) -> Iterator[tuple[str, Any]]:
    if isinstance(value, dict):
        for key, item in value.items():
            yield key, item
            yield from _walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from _walk(item)


@pytest.fixture(params=SCENARIO_IDS)
def scenario(request: pytest.FixtureRequest):
    scenario_id = request.param
    directory = ROOT / "scenarios" / scenario_id
    documents = {name: load_yaml(directory / name) for name in PROFILE_FILES}
    entry = next(item for item in REGISTRY["scenarios"] if item["id"] == scenario_id)
    return scenario_id, entry, documents, directory


def test_registry_entry_matches_the_profile(scenario) -> None:
    scenario_id, entry, documents, directory = scenario
    profile = documents["scenario.yaml"]
    assert directory.is_dir()
    assert entry["path"] == f"scenarios/{scenario_id}"
    assert entry["profile"] == "scenario.yaml"
    assert profile["id"] == scenario_id
    assert profile["version"] == entry["version"]
    assert profile["domain"] == entry["domain"]
    assert profile["delivery"] == entry["delivery"]
    assert profile["verification"] == entry["verification"]
    for name, suffix in SUB_PROFILE_IDS.items():
        assert documents[name]["id"] == f"{scenario_id}.{suffix}", name
        assert documents[name]["version"] == profile["version"], name


def test_exactly_the_seven_documents_ship(scenario) -> None:
    _, _, _, directory = scenario
    assert sorted(path.name for path in directory.iterdir() if path.is_file()) == sorted(
        PROFILE_FILES
    )


def test_status_vocabulary_is_standard(scenario) -> None:
    _, _, documents, _ = scenario
    for name, document in documents.items():
        for key, value in _walk(document):
            if key == "verification":
                assert value in VERIFICATION, f"{name}: {value}"
            if key in {"delivery", "integration", "matching_status"}:
                assert value in DELIVERY, f"{name}: {value}"


def test_no_core_measurement_keys_or_inferences(scenario) -> None:
    scenario_id, _, documents, _ = scenario
    for name, document in documents.items():
        for key, _ in _walk(document):
            assert key not in CORE_FORBIDDEN, f"{scenario_id}/{name}: {key}"
    declared = set(documents["semantics.yaml"]["forbidden_inferences"])
    assert CORE_FORBIDDEN <= declared, scenario_id


def test_every_metric_threshold_is_unset(scenario) -> None:
    _, _, documents, _ = scenario
    for metric in documents["evaluation.yaml"]["metrics"]:
        assert metric["threshold"] is None
        assert metric["threshold_status"] == "not_set"
        assert metric["verification"] == "Unverified"


def test_no_integration_is_claimed(scenario) -> None:
    _, _, documents, _ = scenario
    profile = documents["scenario.yaml"]
    assert profile["delivery"] == "In progress"
    assert profile["verification"] == "Unverified"
    assert {consumer["integration"] for consumer in profile["consumers"]} == {"Not started"}
    assert {consumer["repo"] for consumer in profile["consumers"]} == {
        "jcheng-applications",
        "jcheng-benchmark",
        "jcheng-devices",
        "jcheng-perception",
        "jcheng-simulation",
    }


def test_capability_matching_is_not_started(scenario) -> None:
    _, _, documents, _ = scenario
    requirements = documents["capability-requirements.yaml"]
    assert requirements["matching_status"] == "Not started"
    assert requirements["vocabulary_status"] == "contracted"
    for requirement in (
        requirements["device_requirements"] + requirements["algorithm_requirements"]
    ):
        assert requirement["verification"] == "Unverified"
        assert "device_id" not in requirement
        assert "model" not in requirement


def test_every_profile_has_design_provenance(scenario) -> None:
    scenario_id, _, documents, _ = scenario
    for name, document in documents.items():
        provenance = document["provenance"]
        assert provenance["source_kind"] == "design", f"{scenario_id}/{name}"
        assert provenance["created"] <= provenance["updated"], f"{scenario_id}/{name}"
        assert provenance["sources"], f"{scenario_id}/{name}"


def test_task_references_exist_and_stays_declarative(scenario) -> None:
    _, _, documents, _ = scenario
    classes = {item["id"] for item in documents["semantics.yaml"]["ontology"]}
    stations = {item["id"] for item in documents["environment.yaml"]["stations"]}
    task = documents["task.yaml"]
    goal = task["goal"]
    assert goal["target_class"] in classes
    assert goal["destination"] in classes
    assert goal["destination"] in stations
    keys = {key for key, _ in _walk(task)}
    assert not keys & {"steps", "trajectory", "joint_targets", "waypoints", "gripper_commands"}
    assert task["out_of_scope"]


def test_environment_is_a_design_declaration(scenario) -> None:
    _, _, documents, _ = scenario
    environment = documents["environment.yaml"]
    assert environment["basis"] == "design_target"
    assert {item["verification"] for item in environment["constraints"]} == {"Unverified"}


def test_safety_boundary_points_to_the_system_layer(scenario) -> None:
    _, _, documents, _ = scenario
    boundary = documents["operational-constraints.yaml"]["safety_boundary"]
    assert boundary["owner"] == "jcheng-system"
    assert "jcheng-system" in boundary["statement"]


def test_evaluation_contains_no_result(scenario) -> None:
    _, _, documents, _ = scenario
    evaluation = documents["evaluation.yaml"]
    keys = {key for key, _ in _walk(evaluation)}
    assert not keys & {"result", "measured_value", "observed_value", "score"}
    assert evaluation["reporting"]["owner"] == "jcheng-benchmark"


@pytest.mark.parametrize("scenario_id", NEW_SCENARIO_IDS)
def test_new_scenarios_name_no_device(scenario_id: str) -> None:
    directory = ROOT / "scenarios" / scenario_id
    markers = ("armpi", "hiwonder", "agilex", "piper")
    problems = []
    for name in PROFILE_FILES:
        text = (directory / name).read_text(encoding="utf-8").lower()
        problems.extend(f"{name}: {marker!r}" for marker in markers if marker in text)
    assert not problems, (
        "device identifiers belong in jcheng-devices, not the scenario:\n"
        + "\n".join(problems)
    )
