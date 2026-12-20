# SE Illumination Kit

Reusable infrastructure for building interactive investigations of structural relationships, evidence, assumptions, and change.

An **illuminator** is an interactive instrument for investigating a structural question.
An **investigation** applies that instrument to particular evidence and assumptions.

Use the [Python API](api/index.md) to generate standalone HTML with a question, findings, limitations, selectable configurations, and provenance.
The [SE Partial Evidence Illuminator](https://github.com/structural-explainability/se-illuminator-partial-evidence) uses these controls to explore a missing record.
The kit also provides [command-line help and version reporting](commands.md).
The example and views below describe planned work.

## Example investigation

Suppose two mathematical knowledge graphs connect the same results through different intermediate steps.
An investigator might select a result, compare its proof dependencies, and follow a witness path across a boundary between two parts of the graph.
The investigator could then inspect the evidence for correspondence between steps and identify where the comparison depends on an assumption.

## Candidate views

An illuminator could coordinate several views so that selecting a proof step in one view reveals its supporting records in another.

| View | Question |
| --- | --- |
| Comparison | What is shared, different, or unmatched? |
| Matrix | Which pairs have a recorded relationship? |
| Transitions | What changed between successive states? |
| Witness | Which path or example supports a claim? |
| Boundary | Where do the stated conditions stop applying? |
| Evidence inspector | Which records, assumptions, and computations support this result? |

## Design objectives

The following are design targets for an illuminator.

- Within 30 seconds, a reader can recognize a meaningful problem.
- Within 3 minutes, an investigator can explore an example.
- Within 15 minutes, an investigator can reproduce the example from recorded evidence.

The example should also make clear what another application would need to supply to investigate a different problem.

The [architecture](architecture.md) describes the responsibilities of the kit and domain applications.
