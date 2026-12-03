"""Both shipped boot records seed the run configuration git_serious's schedule targets (tap 0.6).

git_serious's seed carries a github_core schedule whose `SCHEDULED_TARGET` is github_core's one
not_configurable run configuration, seeded by github_core's `run_configuration` bundle. A profile
that seeds a schedule must seed the configuration it targets, and boot does not pull it in
(req-tap-cares-runconfig-seed-guard-3). Both records here seed git_serious, so both seed that bundle,
first. These tests hold that order in place and run core's own seed guard over exactly what each
record seeds.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

_PKG_ROOT = Path(__file__).resolve().parent.parent
_RECORDS = ("ci", "git_serious_double_tap")


def _seed_steps(record: str) -> list[dict]:
    data = json.loads((_PKG_ROOT / "boot" / f"{record}.boot.json").read_text(encoding="utf-8"))
    return [s for s in data["population"]["steps"] if s.get("enabled", True) and s["type"] == "seed-plugin"]


@pytest.mark.parametrize("record", _RECORDS)
def test_each_record_seeds_github_cores_run_configuration_first(record: str) -> None:
    """Every shipped profile that seeds git_serious seeds the configuration its schedule targets, first."""
    steps = _seed_steps(record)

    assert any(s["plugin"] == "git_serious" for s in steps)
    first = steps[0]
    assert (first["plugin"], first.get("bundle")) == ("github_core", "run_configuration")


@pytest.mark.parametrize("record", _RECORDS)
def test_what_each_record_seeds_passes_core_seed_guard(record: str) -> None:
    """The check boot preflight runs, over the plugins and bundles this record seeds (req-tap-cares-runconfig-seed-guard)."""
    from django.apps import apps

    from tap_cares.seed_guard import seed_problems

    bundles: dict[str, set[str] | None] = {}
    for step in _seed_steps(record):
        slug, bundle = step["plugin"], step.get("bundle")
        if bundle is None:
            bundles[slug] = None
        elif bundles.get(slug, set()) is not None:
            bundles.setdefault(slug, set()).add(bundle)

    plugins = [apps.get_app_config(slug) for slug in bundles]
    assert seed_problems(plugins, bundles=bundles) == []
