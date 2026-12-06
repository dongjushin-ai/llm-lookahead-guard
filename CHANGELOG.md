# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.1] - 2026-12-06

### Changed
- The PyPI page now shows the current README, which installs from PyPI (`pip install llm-lookahead-guard`) instead of from GitHub.
- Package author metadata is now `Dongju Shin (DockY)`.

### Added
- `CHANGELOG.md`, `CONTRIBUTING.md`, issue templates (bug, false positive/negative, model cutoff correction) and a pull request template.
- CI and release workflows pin `ubuntu-24.04`: `ubuntu-latest` moved to 26.04, which has no Python 3.9 for `setup-python`.
- A test that keeps the version in `pyproject.toml` and `lookahead_guard.__version__` in sync, so a release tag cannot fail on a mismatch.

## [0.1.0] - 2026-10-18

First public release.

### Added
- `lookahead-guard check`: rules `LAG001`-`LAG003` (model cutoff exposure), `LAG101`-`LAG105` (prompt leaks), `LAG201`-`LAG203` (re-identification cues) and `LAG301`-`LAG302` (response leaks).
- Bundled model cutoff table for 49 OpenAI, Anthropic, Google and Meta model families, each with its vendor source and check date.
- `lookahead-guard mask` with stable `ASSET_n` / `EVENT_n` aliases and relative date offsets, plus `unmask()`.
- `run_ab` for masked-vs-raw A/B comparisons with a 95% confidence interval.
- `--format github` and `--format json` output, and `--fail-on` exit codes for CI.
- Future facts that survive masking (`D+n` offsets) are still reported as `LAG101`.

[Unreleased]: https://github.com/dongjushin-ai/llm-lookahead-guard/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/dongjushin-ai/llm-lookahead-guard/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/dongjushin-ai/llm-lookahead-guard/releases/tag/v0.1.0
