# SE Illumination Kit

[![PyPI](https://img.shields.io/pypi/v/se-illumination-kit?logo=pypi&label=pypi)](https://pypi.org/project/se-illumination-kit/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-illumination-kit/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-illumination-kit)
[![Python versions](https://img.shields.io/pypi/pyversions/se-illumination-kit?logo=python)](https://pypi.org/project/se-illumination-kit/)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9?logo=uv)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-DE5FE9)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-blue)](https://zensical.org/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](https://github.com/structural-explainability/se-illumination-kit/blob/main/LICENSE)

[![CI](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/deploy-zensical.yml)
[![Pre-Release](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/pre-release.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/pre-release.yml)
[![Release](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/release-pypi.yml)
[![Links](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-illumination-kit/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/structural-explainability/se-illumination-kit/security)

> Reusable infrastructure for building interactive investigations 
> of structural relationships, evidence, assumptions, and change.

SE Illumination Kit is a Python toolkit in development for [Structural Explainability](https://github.com/structural-explainability).

The Python API creates standalone HTML investigations from supplied findings.
Readers can switch between recorded evidence and hypothetical configurations, inspect the basis for each statement, and review provenance offline.
The [SE Partial Evidence Illuminator](https://github.com/structural-explainability/se-illuminator-partial-evidence) uses this API to explore whether a conclusion can hold when its supporting witness changes.

The goal is to support illuminators that help researchers,
engineers, analysts, and other domain professionals investigate
structural questions, examine supporting evidence, compare alternatives,
and understand the conditions under which conclusions remain warranted.

## Command-line usage

From a local checkout, run the following commands with uv.

```shell
uv run se-illumination-kit --help
uv run se-illumination-kit --version
```

## What is an illuminator?

An illuminator is an interactive instrument for investigating
a structural question.

An illuminator can be applied to different subjects, bodies of evidence,
assumptions, and configurations.

SE Illumination Kit aims to provide shared infrastructure for developing
independently evolving illuminators across application domains.

For example, a software component appears in one software bill of materials (SBOM) and has no obvious match in another.
A proposed illuminator would let an investigator compare the records, follow the evidence for a possible match, and see which identifiers are missing.
An unmatched record alone does not establish that the component was removed.

## Questions the kit is intended to help investigate

- **Mathematical knowledge** - Which proof dependencies connect two results, and how do those paths differ across knowledge graphs?
- **Formal theories** - Which assumptions limit a result, and what does a computational counterexample show about its applicability?
- **Software supply chain security** - Does component identity survive a transformation, and how does the matching policy affect that assessment?
- **Prospective structural explainability** - Which changes to assumptions or constraints would alter an engineering recommendation?

## Planned capabilities

- Navigate evidence, assumptions, judgments, and limitations.
- Coordinate interactions across multiple views.
- Inspect witnesses, counterexamples, and supporting evidence.
- Trace findings to their scientific sources.
- Preserve investigation configurations for reproduction.

## Relationship to other SE projects

| Project                                                                                   | Responsibility                                                      |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| [SE Visualization Kit](https://github.com/structural-explainability/se-visualization-kit) | Reusable visual representations and interactions                    |
| [SE Illumination Kit](https://github.com/structural-explainability/se-illumination-kit)   | Shared infrastructure for interactive investigations                |
| Specialized illuminators                                                                  | Investigation of particular structural phenomena                    |
| Domain applications                                                                       | Scientific definitions, evidence, calculations, and interpretations |

The preferred initial delivery format is standalone interactive HTML
with accessible alternatives.

---

## Authority Manifest

[.accountability/surfaces.toml](https://github.com/structural-explainability/se-illumination-kit/blob/main/.accountability/surfaces.toml)

## Changelog

[CHANGELOG.md](https://github.com/structural-explainability/se-illumination-kit/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/structural-explainability/se-illumination-kit/blob/main/CITATION.cff)

## Documentation

[SE Illumination Kit Documentation](https://structural-explainability.github.io/se-illumination-kit/)

## Documentation Source

[docs/en](https://github.com/structural-explainability/se-illumination-kit/tree/main/docs/en)

## License

[MIT](https://github.com/structural-explainability/se-illumination-kit/blob/main/LICENSE)

## Repository

[se-illumination-kit](https://github.com/structural-explainability/se-illumination-kit)

## Repository Manifest

[SE_MANIFEST.toml](https://github.com/structural-explainability/se-illumination-kit/blob/main/SE_MANIFEST.toml)
