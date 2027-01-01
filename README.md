# git-serious double-tap

git-serious pointed at the organization that builds TAP. A **double-tap** plugin is one built to
introspect the TAP system and platform itself; this one holds only what is specific to the
unified-systems-com instance of git-serious — the pages and panels needed to work a running example
of our own CI/CD system.

## What this plugin owns

- The unified-systems-com pages: today `/double-tap`, which mounts three git-serious panels
  (status wall, not-observed workflows, the gates) by `USES_PANEL` edge and nothing else.
- The instance's choice of what to look at, in what arrangement.

## What lives elsewhere

- **git_serious** (`git-serious-tap`): the product — landing, org, workflow and gate pages, the
  panels and searches this plugin mounts, and the boot record this instance runs.
- **github_core** (`tap-plugin-github-core`): the GitHub vocabulary and collector.
- The rule: anything a second git-serious instance would also want is built there, not here.

## Scope

No models, edges, collectors or panel types. Manifest + GRIFT only. One install dependency,
`git-serious-tap`, because the GRIFT edges target entity ids git_serious seeds — so git_serious
must be installed and seeded before this plugin (boot-profile order).

## Requires

tap **0.10** (`>=0.10.0-rc.3`), with git_serious 0.4.0 and zizmor 0.5.0 (and, in the boot records,
github_core 0.16.0, compliance_core 0.10.1 and the rest: every pin is that plugin's release on
tap 0.10, tap#1760). tap 0.10 boots fresh grids only. Both records state `install.offline`, and the
GitHub collection configuration states that a run retires nothing (`reconcile_authority: false`,
`reconcile_budget: 0`), which is what a run did before the setting existed. From v0.3.0 github_core's collector
is configurable: the `github_core:collector` envelope holds only the credential (token or App
id/key), `app_slug` and `api_base_url`, and an envelope still carrying `owner`, `repos` or
`initial_run_limit` is refused. Those moved to the GitHub run configuration the instance record
declares (`01a23a4b-1857-7880-a905-bcd1e13a0980`, the id git_serious's schedule targets: the
three repositories the envelope used to name, `initial_run_limit` 10). The credential-free `ci`
record declares no configuration and seeds every git_serious bundle but `schedule`. A grid that ran
github_core 0.15.2 or earlier is reloaded on a fresh volume (tap#1502). From v0.2.0 the demo strip
reads collection jobs by `status` and `conclusion` (the 0.6.4 run report). Releases up to v0.1.4
require tap 0.4.9 and do not boot on tap 0.6. `specs/spec-git-serious-double-tap-v0.md`
§ Core Floor And Composition and § Configurable GitHub Collection have the detail.

## Read first

- `specs/spec-git-serious-double-tap-v0.md` — the plugin spec; one requirement per page.
- `tap_plugin/git_serious_double_tap/grift/home.grift.json` — the home page bundle.
- Core: `tap_plugins/specs/spec-tap-plugin-architecture.md`, `tap_grid/specs/spec-grift-v0.md`.

## The composition record

`tap_plugin/git_serious_double_tap/boot/git_serious_double_tap.boot.json` is the reproducible
instance profile: git-serious's closure at the same pins, then this plugin; seeds in that order;
declares the GitHub run configuration git_serious's schedule targets and fires the github_core
collector through it (three unified-systems-com repositories); and **decides the landing page** —
`web.landing_entity_id` + `web.landing_slug` pin `/double-tap` by entity id (core
`req-web-page-landing`). Boot it from a core checkout with
`scripts/spawn-session.sh <label> --from <pointer>` (see `spec-tap-boot-bootstrap.md`). It needs a
core that carries the `web` section (tap#340); on an older core the record fails schema
validation, which is the right loud failure. No credential, path or local override is committed:
the `github_core:collector` secret is declared, never embedded.

## Install and validate

Add to a git-serious boot profile, after git_serious in both sections:

```json
{ "slug": "git_serious_double_tap", "enabled": true,
  "source": { "type": "editable", "path": "_dev-plugins/git_serious_double_tap" } }
{ "type": "seed-plugin", "plugin": "git_serious_double_tap", "enabled": true }
```

Then, in a core checkout: `uv run python -m tap.preboot --profile <profile>` (conformance,
reconciliation and dependency gates), `manage.py plugins` (the report), and `GET /double-tap`.
Structure-only validation with no Django: `python -m tap_plugins.validate_plugin tap_plugin/git_serious_double_tap`.
