"""Offline regression tests for section 11.8.1. Run python -m pytest."""
import pytest
from ch11_07_legal_pipeline_production import StageFailure, run_pipeline


def unavailable(evidence):
    raise TimeoutError("fixture timeout")


def workers():
    return {
        "extract": lambda evidence: ([evidence["document"]], 2),
        "research": lambda evidence: (["fixture citation"], 3),
        "write": lambda evidence: ((evidence["extract"], evidence.get("research", [])), 4),
    }


def test_happy_path():
    memo, stages = run_pipeline("sample", workers())
    assert memo == (["sample"], ["fixture citation"])
    assert [s.input_tokens for s in stages] == [2, 3, 4]
    assert all(s.success and s.attempts == 1 for s in stages)


def test_optional_stage_can_degrade():
    memo, stages = run_pipeline("sample", {**workers(), "research": unavailable})
    assert memo == (["sample"], [])
    assert stages[1].attempts == 2 and not stages[1].success


@pytest.mark.parametrize("required", ["extract", "write"])
def test_required_failure_stops(required):
    with pytest.raises(StageFailure) as failure:
        run_pipeline("sample", {**workers(), required: unavailable})
    assert failure.value.metrics[-1].stage == required
    assert failure.value.metrics[-1].attempts == 2
