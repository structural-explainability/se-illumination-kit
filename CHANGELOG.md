# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)** and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

### Changed

- Changed license to Apache 2.0.
- Updated the shared project files with `pup-up`.
- Docs deployment uses no caches, so that old files are never published.

---

## [0.1.0] - 2026-12-20

### Added

- Initial Python package and project metadata for SE Illumination Kit.
- Standalone HTML investigations with a recorded view, selectable hypotheses, scientific roles, and provenance.
- Validation of supplied input and code digest formats while preserving domain records.
- Reusable provenance disclosure for specialized investigations using experimental evidence metadata.
- Command-line help with or without `--help` and installed version reporting with `--version`.
- Tests for package version consistency, help output, and rejection of unsupported or abbreviated options.
- Documentation of planned investigations, accessibility objectives, and domain responsibilities.

---

## Notes on versioning and releases

- The project uses **SemVer**.
  - **MAJOR** - breaking changes
  - **MINOR** - backward-compatible changes
  - **PATCH** - fixes, documentation, tooling
- Versions are driven by git tags.
- Release tags follow the pattern `vX.Y.Z`.

## Release Procedure (Required)

The following procedure applies when preparing a release.

### Task 1. Update release metadata (manual edits)

1.1. `CHANGELOG.md`: add section, move unreleased entries, update links
1.2. `CITATION.cff`: update version and date-released
1.3. `pyproject.toml`: update [tool.hatch] `version.fallback-version`

### Task 2. Set up and Validate

On Windows, tool updates and Markdown checks are recommended.

```shell
git update-git-for-windows
uv self update
uvx pup-clean@latest
uvx pup-clean@latest --delete
npx markdownlint-cli2 --fix

# check complexity; no output is good C or below is good
uvx radon cc src -s -a -n C
uvx radon cc src -s -a
uvx radon mi src -s
```

Required. Update GitHub Actions and
pin all action references to specific vx.y.z SHAs.
Then audit the resulting GitHub configuration
for security findings.
Informational/ignored and some suppressed are fine.

```shell
uvx gha-tools@latest autoupdate --pin=all -s specific --write .github/workflows
uvx zizmor@latest .github/
```

Release setup follows these checks.
On macOS and Linux, the setup command is `bash sit.sh`.

```shell
./rel.ps1
./sit.ps1
uvx cffconvert --validate
uvx --with packaging validate-pyproject pyproject.toml
uvx se-manifest-schema validate-manifest --strict
```

After successful validation, the distribution checks are required.

```shell
uv build
uvx twine check dist/*
```

The script must complete successfully before the next step.

### Task 3. Commit, push, and tag

```shell
git add -A
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

The GitHub Actions runs must succeed before tagging.

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

### Task 4. After tagging, verify tag consistency

```shell
uvx se-manifest-schema check-version --require-tag
```

This check compares the citation version with the pushed Git tag.
It requires the tag to have been pushed.

## Only As Needed (delete a tag)

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/structural-explainability/se-illumination-kit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/structural-explainability/se-illumination-kit/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
