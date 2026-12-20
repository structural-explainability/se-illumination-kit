# DECISIONS

<!-- markdownlint-disable MD024 -->

Architectural decisions for `se-illumination-kit`.

This document records current load-bearing decisions, rationale, and consequences.

> Use **illumination** for the activity,
> **illuminator** for the instrument, and
> **investigation** for its application to particular evidence.

---

## ILK-D-0001: Provide shared investigation infrastructure

### Date recorded

2026-12-20

### Decision

SE Illumination Kit provides shared infrastructure for building
interactive investigations of structural relationships.

SE Visualization Kit provides reusable visual representations
and interactions.

Specialized illuminators organize investigations of particular
structural phenomena.

### Rationale

Multiple investigations can share capabilities for examining
evidence, comparing alternatives, navigating assumptions,
and preserving provenance.

Explicit responsibilities support independent development,
testing, distribution, and evolution.

### Consequences

The kit may coordinate visualization capabilities and
investigation state.

Specialized investigative behavior remains with the
appropriate illuminator.

General-purpose rendering capabilities remain with
SE Visualization Kit.

---

## ILK-D-0002: Preserve scientific authority

### Date recorded

2026-12-20

### Decision

Scientific and domain applications retain ownership of definitions,
calculations, evidence, assumptions, evaluation criteria,
proofs, and interpretations.

### Rationale

A common investigative experience can support multiple disciplines
while preserving their distinct scientific meanings.

### Consequences

Investigations must preserve distinctions among observations,
assumptions, computed results, computational evidence,
formal proofs, interpretations, and recommendations.

The kit defines no universal scientific evidence schema.

Investigation input contracts remain open until concrete
applications establish their requirements.

---

## ILK-D-0003: Support independently evolving illuminators

### Date recorded

2026-12-20

### Decision

Specialized illuminators may evolve independently and use
the shared investigation infrastructure through explicit
interfaces.

### Rationale

Small components with visible dependencies support focused
development, independent validation, and controlled evolution.

### Consequences

The kit remains independent of individual specialized
illuminators, domain applications, and modeling environments.

Shared capabilities should emerge from demonstrated
investigative requirements.

Composition of investigations remains an architectural
consideration for future development.

---

## ILK-D-0004: Prefer accessible and reproducible investigations

### Date recorded

2026-12-20

### Decision

The preferred initial delivery format is standalone
interactive HTML.

Investigations should preserve access to supplied evidence,
assumptions, limitations, and provenance.

### Rationale

Investigators should be able to examine and revisit findings
without requiring access to the original development environment.

### Consequences

Designs should support accessible alternatives, persistent
evidence inspection, and reproducible investigation configurations.

The distinction between recorded observations and hypothetical
configurations must remain visible.

---

## ILK-D-0005: Retain the shared Python workflow

### Date recorded

2026-12-20

### Decision

The project retains Python 3.15, uv, Hatchling, Hatch VCS,
and the configured quality checks.

Zensical and mkdocstrings remain the documentation tools.

### Rationale

The shared workflow keeps development, packaging,
and documentation consistent with other SE Python projects.

### Consequences

The package starts without runtime dependencies.

Dependencies will be introduced as required by implemented
investigation capabilities.

API documentation draws on source docstrings.

---

## ILK-D-0006: Keep findings separate from source records

### Date recorded

2026-12-20

### Decision

The kit displays supplied findings, their roles and bases, and provenance.
The illuminator supplies the recorded configuration and labels each hypothetical alternative.

### Rationale

Different producers organize their records and file digests differently.
They can supply named digests without adopting a common scientific record format.

### Consequences

The renderer checks digest syntax and leaves records opaque.
It cannot verify the files or establish the completeness of a set of alternatives.
Only information supplied for display appears in the standalone page.

<!-- markdownlint-enable MD024 -->
