"""Check metadata validation, configuration controls and safe text output."""

import pytest

from se_illumination_kit.investigation import (
    Evidence,
    Finding,
    render_investigation,
    render_provenance,
)


def test_specialized_provenance():
    files = {"source": "a" * 64}
    evidence = Evidence("model", "scope", "private", files, files)
    fragment = render_provenance(evidence, "run <case>")
    assert "run &lt;case&gt;" in fragment
    assert "private" not in fragment
    assert "<details>" in fragment and "<html" not in fragment


def test_render():
    files = {"<input>": "a" * 64}
    evidence = Evidence("schema", "meaning", "private payload", files, files, "2026")
    facts = [Finding("Observation", "<script>alert(1)</script>", "measurement")]
    page = render_investigation(
        question="What?",
        shows="Yes",
        limits="Unknown",
        evidence=evidence,
        recorded=facts,
        hypotheses={"A&B": facts},
        reproduce="run",
    )
    assert "private payload" not in page and "<script>" not in page
    assert "&lt;script&gt;" in page and "&lt;input&gt;" in page
    assert 'id="v0" checked' in page and 'for="v1"' in page
    assert "Hypothetical · A&amp;B" in page
    assert "Restore recorded view" in page and "2026" in page
    assert "a" * 64 in page and "measurement" in page


@pytest.mark.parametrize("bad", [{}, {"x": "f" * 63}, {"x": "z" * 64}, {" ": "0" * 64}])
def test_invalid_provenance(bad):
    with pytest.raises(ValueError):
        Evidence("schema", "meaning", None, bad, {"code": "a" * 64})
