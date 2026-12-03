"""What each shipped boot record seeds passes core's seed guard (tap 0.6, github_core >= 0.15.3).

git_serious >= 0.3.0 seeds a github_core schedule whose `SCHEDULED_TARGET` is the GitHub run
configuration git_serious's product record declares, `01a23a4b-1857-7880-a905-bcd1e13a0980`.
github_core 0.15.3 made its collector configurable and seeds no configuration for it, so a profile
that seeds that schedule must declare the configuration itself, under exactly that entity_id
(req-tap-cares-runconfig-seed-guard-1, -3). The instance record seeds every git_serious bundle and
declares it; the credential-free `ci` record declares no configuration, so it seeds every
git_serious bundle but `schedule`. These tests hold that in place and run core's own seed guard
over exactly what each record seeds and declares.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

_PKG_ROOT = Path(__file__).resolve().parent.parent
_RECORDS = ("ci", "git_serious_double_tap")
#: The configuration git_serious 0.3.0's schedule bundle targets (its grift/schedule.grift.json).
_GIT_SERIOUS_SCHEDULE_TARGET = "01a23a4b-1857-7880-a905-bcd1e13a0980"
_COLLECTOR = "github_core:github_core"
_ENVELOPE_REF = "github_core:collector"
#: The owner-ruled GitHub configuration (Q49/Q52/Q53, 2026-12-02): exactly what the repos-only
#: envelope collected before github_core 0.15.3, with its old default initial_run_limit.
_RULED_SETTINGS = {
    "scope": {
        "by": "repositories",
        "repos": [
            "unified-systems-com/grid-fixtures-tap",
            "unified-systems-com/gryphon-playground-tap",
            "unified-systems-com/identity-core-tap",
        ],
    },
    "initial_run_limit": 10,
}


def _record(name: str) -> dict:
    return json.loads((_PKG_ROOT / "boot" / f"{name}.boot.json").read_text(encoding="utf-8"))


def _seeded_bundles(record: dict) -> dict[str, set[str] | None]:
    """What a record's enabled seed steps seed, per plugin, as boot preflight judges it."""
    selected: dict[str, set[str] | None] = {}
    for step in record["population"]["steps"]:
        if step["type"] != "seed-plugin" or not step.get("enabled", True):
            continue
        slug, bundle = step["plugin"], step.get("bundle")
        if bundle is None:
            selected[slug] = None
        elif slug not in selected:
            selected[slug] = {bundle}
        elif (names := selected[slug]) is not None:
            names.add(bundle)
    return selected


@pytest.mark.parametrize("record", _RECORDS)
def test_what_each_record_seeds_passes_core_seed_guard(record: str) -> None:
    """The check boot preflight runs, over the bundles this record seeds and the configurations it declares."""
    from django.apps import apps

    from tap_cares.seed_guard import seed_problems

    data = _record(record)
    selected = _seeded_bundles(data)
    assert "git_serious" in selected
    declared = [c["entity_id"] for c in data.get("configurations", [])]
    plugins = [apps.get_app_config(slug) for slug in selected]
    assert seed_problems(plugins, bundles=selected, profile_configurations=declared) == []


def test_the_instance_record_declares_the_configuration_git_serious_schedule_targets() -> None:
    """One GitHub configuration, under git_serious's schedule target, with the ruled settings."""
    record = _record("git_serious_double_tap")
    (entry,) = record["configurations"]
    assert entry["entity_id"] == _GIT_SERIOUS_SCHEDULE_TARGET
    assert entry["collector"] == _COLLECTOR
    assert entry["enabled"] is True
    assert entry["settings"] == _RULED_SETTINGS
    assert entry["secret"] == _ENVELOPE_REF
    assert _ENVELOPE_REF in {f"{s['scope']}:{s['key']}" for s in record["required_secrets"]}
    assert _seeded_bundles(record)["git_serious"] is None, "the instance record seeds every git_serious bundle"


def test_the_instance_record_fires_github_core_through_its_configuration() -> None:
    record = _record("git_serious_double_tap")
    (fire,) = [s for s in record["population"]["steps"] if s.get("key") == _COLLECTOR]
    assert fire["configuration"] == _GIT_SERIOUS_SCHEDULE_TARGET


def test_the_configuration_settings_pass_the_collectors_schema() -> None:
    """The offline check boot preflight runs on the entry (req-tap-cares-runconfig-boot-1)."""
    from tap_cares.registry import collector_registry
    from tap_cares.run_configuration import check_declaration, validation_errors

    declaration = check_declaration(collector_registry.get(_COLLECTOR))
    assert declaration.configurable, "github_core >= 0.15.3's collector is configurable"
    (entry,) = _record("git_serious_double_tap")["configurations"]
    assert validation_errors(declaration, entry["settings"]) == []


def test_the_ci_record_seeds_every_git_serious_bundle_but_the_schedule_and_no_configuration() -> None:
    """No credential, so no configuration, so no schedule; every other git_serious bundle is still seeded."""
    from django.apps import apps

    record = _record("ci")
    assert "configurations" not in record
    assert "required_secrets" not in record
    every = {b.name for b in apps.get_app_config("git_serious").manifest.grift}
    assert _seeded_bundles(record)["git_serious"] == every - {"schedule"}
