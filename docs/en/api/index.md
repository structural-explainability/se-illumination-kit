# API Reference

The evidence representation is experimental.
Each originating investigation defines admissibility, scientific meaning, and the scope of any completeness claim.
Use `render_provenance` to include the same evidence disclosure in a specialized page.

Pass input and code digests as mappings from file names to SHA-256 strings.
The kit validates their format and displays the supplied metadata.
It does not verify the files or embed the raw records.
Review all displayed fields for sensitive information before sharing a page.

```python
from hashlib import sha256
from pathlib import Path

from se_illumination_kit.investigation import Evidence, Finding, render_investigation

data = b"A ? B"
source = Path(__file__)
evidence = Evidence(
    schema="sequence/1",
    semantics="A question mark indicates an unobserved value.",
    records=data,
    inputs={"sequence": sha256(data).hexdigest()},
    code={source.name: sha256(source.read_bytes()).hexdigest()},
)
page = render_investigation(
    question="Which values were observed?",
    shows="The endpoints differ.",
    limits="The middle value is unknown.",
    evidence=evidence,
    recorded=[Finding("Observation", data.decode(), "Recorded sequence")],
    hypotheses={"Middle A": [Finding("Hypothesis", "A A B", "Assume A")]},
    reproduce=f"uv run {source.name}",
)
Path("sequence.html").write_text(page, encoding="utf-8")
```

The [architecture](../architecture.md) describes the intended division of responsibilities.

::: se_illumination_kit.investigation
