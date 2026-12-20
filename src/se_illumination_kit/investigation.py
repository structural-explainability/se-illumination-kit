"""Build a self-contained investigation from supplied findings and provenance."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from html import escape
import re


def _text(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty text")
    return escape(value)


@dataclass(frozen=True)
class Evidence:
    """Experimental metadata for domain-owned records and their sources.

    Digest validation checks syntax only. Records remain opaque and private.
    """

    schema: str
    semantics: str
    records: object
    inputs: Mapping[str, str]
    code: Mapping[str, str]
    generated: str | None = None

    def __post_init__(self) -> None:
        """Check metadata without opening files or interpreting records."""
        _text(self.schema)
        _text(self.semantics)
        if self.generated is not None:
            _text(self.generated)
        for files in (self.inputs, self.code):
            if not files:
                raise ValueError("Supply input and code provenance")
            for name, digest in files.items():
                _text(name)
                if not isinstance(digest, str) or not re.fullmatch(
                    "[0-9a-fA-F]{64}", digest
                ):
                    raise ValueError(f"Invalid SHA-256 for {name}")


@dataclass(frozen=True)
class Finding:
    """A supplied statement with an explicit scientific role and basis."""

    role: str
    statement: str
    basis: str


def _list(findings: Sequence[Finding]) -> str:
    if not findings:
        raise ValueError("Each configuration needs a finding")
    return "".join(
        f"<li><strong>{_text(f.role)}</strong><p>{_text(f.statement)}</p>"
        f"<small>Basis · {_text(f.basis)}</small></li>"
        for f in findings
    )


def render_investigation(
    *,
    question: str,
    shows: str,
    limits: str,
    evidence: Evidence,
    recorded: Sequence[Finding],
    hypotheses: Mapping[str, Sequence[Finding]],
    reproduce: str,
) -> str:
    """Return standalone HTML with keyboard-selectable configurations.

    Args:
        question: The investigation's central question.
        shows: A finding supported by the supplied evidence.
        limits: What the investigation cannot establish.
        evidence: Metadata and opaque domain records.
        recorded: Findings for the recorded configuration.
        hypotheses: Named alternatives with their supplied findings.
        reproduce: Instructions for recreating this investigation.
    """
    controls = []
    for i, (label, findings) in enumerate(
        [("Recorded", recorded), *hypotheses.items()]
    ):
        title = "Restore recorded view" if not i else f"Hypothetical · {_text(label)}"
        checked = " checked" if not i else ""
        state = "Recorded" if not i else f"Hypothetical · {_text(label)}"
        controls.append(
            f'<input type="radio" name="view" id="v{i}"{checked}>'
            f'<label for="v{i}">{title}</label>'
            f"<section><h3>{state}</h3><ul>{_list(findings)}</ul></section>"
        )
    heading = _text(question)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading}</title><style>{_STYLE}</style></head>
<body><main><header>Structural Explainability / Investigation</header>
<h1>{heading}</h1>
<div class="scope"><article><h2>Shows</h2>{_text(shows)}</article>
<article><h2>Does not show</h2>{_text(limits)}</article></div>
<fieldset><legend>Explore configurations</legend>{"".join(controls)}</fieldset>
{render_provenance(evidence, reproduce)}
</main></body></html>"""


def render_provenance(evidence: Evidence, reproduce: str) -> str:
    """Render an escaped provenance disclosure for a standalone investigation.

    Args:
        evidence: Experimental metadata with opaque records.
        reproduce: Instructions for recreating the investigation.
    """
    files = "".join(
        f"<dt>{kind} · {_text(path)}</dt><dd><code>{_text(digest)}</code></dd>"
        for kind, entries in (("Input", evidence.inputs), ("Code", evidence.code))
        for path, digest in entries.items()
    )
    return f"""<details><summary>Evidence and reproduction</summary>
<p>{_text(evidence.schema)}</p><p>{_text(evidence.semantics)}</p>
<p>Generation details · {_text(evidence.generated or "Not supplied")}</p>
<h3>Supplied SHA-256 digests</h3><dl>{files}</dl>
<h3>Reproduce</h3><code>{_text(reproduce)}</code></details>"""


_STYLE = """
:root{color-scheme:light dark;--ink:light-dark(#163e43,#94e2d2);--line:light-dark(#cadbd6,#445957)}
body{font:1.05rem/1.55 system-ui;margin:0;background:light-dark(#f6f8f5,#112024)}
main{max-width:54rem;margin:auto;padding:5vh 5vw;overflow-wrap:anywhere}
header,strong{color:var(--ink);text-transform:uppercase;letter-spacing:.11em;font-size:.8rem}
h1{font:normal clamp(2rem,5vw,3.5rem)/1.12 Georgia,serif;color:var(--ink)}
.scope{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,18rem),1fr));gap:1rem}
article,section{background:light-dark(white,#192d32);padding:1.25rem;border-radius:.6rem}
article{border-top:4px solid #278273}article+article{border-color:#c17a37}
h2,h3,legend,summary{font-size:1.15rem;font-weight:650;margin:0 0 .45rem}
fieldset{border:0;padding:0;margin:2rem 0;min-width:0;display:flex;flex-wrap:wrap;gap:.55rem}
input{position:absolute;opacity:0;width:1px;height:1px}
label{padding:.55rem .85rem;border:1px solid var(--line);border-radius:2rem;cursor:pointer}
input:checked+label{background:var(--ink);color:light-dark(white,#112024);font-weight:bold}
input:focus-visible+label{outline:3px solid #d98020;outline-offset:2px}
section{order:1;flex:1 1 100%;display:none;margin-top:.6rem}
input:checked+label+section{display:block}
ul{list-style:none;padding:0;margin:0}li,details{border-top:1px solid var(--line);padding:.8rem 0}
p{margin:.3rem 0}summary{cursor:pointer}dd{margin:0 0 .85rem}code{white-space:pre-wrap}
@media print{section,details>*{display:block}label,input{display:none}}
"""
