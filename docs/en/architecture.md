# Architecture

## Responsibilities

Domain applications define the scientific meaning of the relationships under investigation.
They generate evidence, perform calculations, run models, choose assumptions and evaluation criteria, and supply formal proofs and scientific interpretations.

[SE Visualization Kit](https://github.com/structural-explainability/se-visualization-kit) provides reusable visual representations and interactions.
[SE Illumination Kit](https://github.com/structural-explainability/se-illumination-kit) is intended to coordinate views and preserve the state of an investigation.
Both kits are engines.
Each specialized illuminator defines how investigators explore a particular structural phenomenon.

Investigators should be able to select related items, compare alternatives, navigate evidence, and trace results to their sources.
Reproducible artifacts should preserve enough context to revisit the investigation from recorded evidence.

[SE Partial Evidence Illuminator](https://github.com/structural-explainability/se-illuminator-partial-evidence) supplies observations and alternative completions to the kit.
Its comparison of divergence witnesses stays in the illuminator.
No universal scientific evidence schema has been established.

## Scientific Communication

A view should distinguish source observations from assumptions and identify computed results.
It should show how a result serves as computational evidence and identify any formal proof separately.
An investigator's interpretation and any resulting recommendation should each be labeled.

For example, a comparison of software bills of materials may leave a component unmatched.
The reason matters.

| Finding               | Meaning                                                  |
| --------------------- | -------------------------------------------------------- |
| Absence of evidence   | The available records provide no support for a match.    |
| Missing information   | A field needed to assess the match is unavailable.       |
| Inapplicability       | The matching rule does not apply to this kind of record. |
| Bounded search result | The search found no match within its stated limits.      |
| Formal impossibility  | A proof rules out a match under the stated assumptions.  |

## Accessibility and Delivery

Intellectual accessibility starts with a recognizable question and explanations of unfamiliar terms.
Technical accessibility favors an example that opens in a browser with minimal setup.
Accessibility for people with disabilities calls for keyboard navigation, meaningful labels, and tabular alternatives that convey the same relationships as the visual view.

The preferred initial format is standalone interactive HTML.
The kit uses native radio controls and a disclosure panel for offline access to provenance.
The package currently has no runtime dependencies.
