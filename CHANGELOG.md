# Changelog

## [0.4.0](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.3.1...v0.4.0) (2027-01-01)


### ⚠ BREAKING CHANGES

* requires tap 0.10, which boots fresh grids only. A grid built by an earlier tap must be rebuilt.

### Bug Fixes

* run on tap 0.10 ([8bcd088](https://github.com/unified-systems-com/git-serious-double-tap/commit/8bcd0882a165bc04766dcce26c657623c4508ba9))

## [0.3.1](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.3.0...v0.3.1) (2026-12-08)


### Bug Fixes

* call TAP's API at /api/tap_grid/ instead of the /api/v1/ transition ([8415441](https://github.com/unified-systems-com/git-serious-double-tap/commit/841544177ca86dcc9c05d7b356d15435cb4d0c87))
* raise the tap floor to v0.7.1 (tap[#1760](https://github.com/unified-systems-com/git-serious-double-tap/issues/1760)) ([0bda481](https://github.com/unified-systems-com/git-serious-double-tap/commit/0bda4819e0b0272e0e79ae1a8396c5525215d9be))
* raise the tap floor to v0.7.1 (tap[#1760](https://github.com/unified-systems-com/git-serious-double-tap/issues/1760)) ([ebb578d](https://github.com/unified-systems-com/git-serious-double-tap/commit/ebb578dded778392367536614eadf497b005ed2b))

## [0.3.0](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.2.0...v0.3.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* **boot:** requires tap 0.6.4, github_core 0.15.3 and git_serious 0.3.0. Remove owner, repos and initial_run_limit from the github_core:collector envelope; it holds only the credential, app_slug and api_base_url. A grid that ran github_core 0.15.2 or earlier must be reloaded on a fresh volume (tap#1502).

### Features

* **boot:** repin to configurable github_core 0.15.3, git_serious 0.3.0, zizmor 0.4.0 ([11118a2](https://github.com/unified-systems-com/git-serious-double-tap/commit/11118a23efb5ea8258aaac0a7a6bcdedff7b316b))

## [0.2.0](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.1.4...v0.2.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* **tap:** requires tap 0.6.4 and git_serious 0.2.0. Both boot records now seed github_core's run_configuration bundle before git_serious, and releases up to v0.1.4 do not boot on tap 0.6.

### Features

* read collection jobs through the run report (tap[#1447](https://github.com/unified-systems-com/git-serious-double-tap/issues/1447)) ([200f379](https://github.com/unified-systems-com/git-serious-double-tap/commit/200f3794024d0125d56e3865f3e6dfdbb05929e8))
* **tap:** cut over to tap v0.6.4 ([cf4412b](https://github.com/unified-systems-com/git-serious-double-tap/commit/cf4412b8e65a4efc3133cc316cbf29acb87362f4))

## [0.1.4](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.1.3...v0.1.4) (2026-11-25)


### Bug Fixes

* **boot:** pin format "1" releases in the in-package boot records ([1fd375c](https://github.com/unified-systems-com/git-serious-double-tap/commit/1fd375c9c33ade58aaecabba61f6d631728b9eff))
* **boot:** pin format "1" releases in the in-package boot records ([8219098](https://github.com/unified-systems-com/git-serious-double-tap/commit/8219098a9b13625ed72afbc5b855161b549c13fc))

## [0.1.3](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.1.2...v0.1.3) (2026-11-25)


### Bug Fixes

* raise requires_tap to 0.4.9 (GRIFT format "1" documents) ([93ff6a7](https://github.com/unified-systems-com/git-serious-double-tap/commit/93ff6a7b11e9c81cd6f26bad6372127a1d9213ce))
* raise requires_tap to 0.4.9 (GRIFT format "1" documents) ([b97d80d](https://github.com/unified-systems-com/git-serious-double-tap/commit/b97d80d61f5c777e579054b7b285ce8cae1097a8))

## [0.1.2](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.1.1...v0.1.2) (2026-11-25)


### Miscellaneous Chores

* release 0.1.2 ([c654f97](https://github.com/unified-systems-com/git-serious-double-tap/commit/c654f979106c4a51e6e6423e7f307f0e8dc69988))

## [0.1.1](https://github.com/unified-systems-com/git-serious-double-tap/compare/v0.1.0...v0.1.1) (2026-11-19)


### Features

* **ci:** add the hourly product-health check [via bom-bom-support] ([30e9065](https://github.com/unified-systems-com/git-serious-double-tap/commit/30e9065d5a997b6ae707c76bfb3fe0af46ad8e6f))
