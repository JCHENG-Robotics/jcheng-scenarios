"""Repository contract: files, versions, manifest and release policy."""

from __future__ import annotations

from pathlib import Path

import yaml

from jcheng_scenarios import __version__
from jcheng_scenarios.registry import load_profile

ROOT = Path(__file__).resolve().parents[1]


def test_version_matches_package_manifest_and_catalog() -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    manifest = yaml.safe_load((ROOT / "capability.yaml").read_text(encoding="utf-8"))
    registry = yaml.safe_load((ROOT / "registry.yaml").read_text(encoding="utf-8"))
    profile = yaml.safe_load(
        (ROOT / "scenarios" / "ore_sorting" / "scenario.yaml").read_text(encoding="utf-8")
    )
    catalog_version = (ROOT / "CATALOG_VERSION").read_text(encoding="utf-8").strip()
    assert version == __version__ == manifest["version"]
    assert {entry["version"] for entry in registry["scenarios"]} == {catalog_version}
    assert profile["version"] == catalog_version


def test_capability_manifest_is_canonical_offline() -> None:
    manifest = yaml.safe_load((ROOT / "capability.yaml").read_text(encoding="utf-8"))
    assert set(manifest) == {
        "schema_version",
        "name",
        "version",
        "contract",
        "safety",
        "hardware_access",
        "runtime",
    }
    assert manifest["schema_version"] == 1
    assert manifest["name"] == "jcheng-scenarios"
    assert manifest["contract"] == {
        "interfaces": ">=0.9,<0.10",
        "contract_hash": (
            "sha256:e2688e9370382127d5886f3d50bfae37caed244a1eb8ce24cf27e94be44cd74f"
        ),
        "system_api": ">=0.1,<0.2",
    }
    assert manifest["safety"] == {
        "class": "offline",
        "scopes": [],
        "requires_lease": True,
        "max_rate_hz": 1,
        "deadman_ms": 500,
    }
    assert manifest["hardware_access"] == "none"
    assert manifest["runtime"] == {
        "ros_domains": [],
        "publishes": [],
        "subscribes": [],
    }


def test_registry_lists_every_shipped_scenario() -> None:
    registry = yaml.safe_load((ROOT / "registry.yaml").read_text(encoding="utf-8"))
    ids = [entry["id"] for entry in registry["scenarios"]]
    shipped = sorted(path.name for path in (ROOT / "scenarios").iterdir() if path.is_dir())
    assert shipped and sorted(ids) == shipped


def test_load_profile_round_trip() -> None:
    profile = load_profile(ROOT, "ore_sorting")
    assert profile["id"] == "ore_sorting"
    assert set(profile["profiles"]) == {
        "environment",
        "semantics",
        "task",
        "capability_requirements",
        "operational_constraints",
        "evaluation",
    }
