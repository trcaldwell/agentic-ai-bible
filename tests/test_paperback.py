from pathlib import Path
import json
import subprocess
import sys
import pytest

CHAPTERS = Path(__file__).resolve().parents[1] / "chapters"
sys.path.insert(0, str(CHAPTERS / "ch21"))
sys.path.insert(0, str(CHAPTERS / "ch11"))

from agent_loop import replay, run
from support import assess
from research import brief
from alerts import triage
from ch11_01_supervisor_worker import run_supervisor_pipeline, SUPERVISOR_SYSTEM
import ch11_05_domain_supervisor as hierarchy
from ch11_06_shared_state import SharedState
from ch11_09_agent_message import AgentMessage


@pytest.mark.parametrize(("script", "expected"), [
    ("support.py", ["30 DRAFT eligible A17 order/policy/finish",
                    "31 DRAFT outside window A17 order/policy/finish",
                    "None REVIEW invalid order age order/policy/finish"]),
    ("research.py", ["HOLD one origin release/bulletin/finish",
                     "BRIEF 18 depots [release-7, survey-2] release/bulletin/finish",
                     "REVIEW conflicting counts release/bulletin/finish"]),
    ("alerts.py", ["e7 QUEUE new sample/rule/finish", "e7 QUEUE existing sample/rule/finish",
                   "e8 CLOSE below threshold sample/rule/finish"]),
])
def test_printed_outputs(script, expected, tmp_path):
    result = subprocess.run([sys.executable, str(CHAPTERS / "ch21" / script)],
                            cwd=tmp_path, check=True, capture_output=True, text=True)
    assert result.stdout.splitlines() == expected


def test_exit_conditions():
    assert assess(30, replay("order", "finish"))[0] == "REVIEW missing evidence"
    assert assess(30, replay("order", "order"))[0] == "REVIEW invalid action"
    assert brief("release-7", 18, replay("release", "finish"))[0] == "REVIEW incomplete search"
    assert run("", {"a": lambda: 1}, str, replay("a", "finish"), budget=1)[0] == "REVIEW budget"


def test_reopened_queue(tmp_path):
    db = tmp_path / "events.db"
    def deliver(event):
        return triage(db, event, 10, replay("rule", "sample", "finish"))[0]
    assert [deliver(i) for i in ("1", "1", "2")] == ["QUEUE new", "QUEUE existing", "QUEUE new"]


def test_shared_state_rejects_stale_publish():
    state = SharedState()
    version, _ = state.snapshot()
    state.publish(version, {"facts": ["a"]})
    _, copy = state.snapshot()
    copy["facts"].clear()
    assert state.snapshot()[1]["facts"] == ["a"]
    with pytest.raises(ValueError):
        state.publish(version, {"facts": []})


def test_message_envelope():
    msg = AgentMessage("extractor", "writer", "id", "sample")
    assert AgentMessage.decode(msg.encode()) == msg
    with pytest.raises(ValueError):
        AgentMessage.decode(msg.encode().replace('"version": 1', '"version": 2'))


def test_supervisor_selects_workers():
    prompts = []
    def worker(prompt, payload):
        prompts.append(prompt)
        if prompt == SUPERVISOR_SYSTEM:
            allowed = json.loads(payload)["allowed"]
            return json.dumps({"next": "writer" if "writer" in allowed else "extractor"})
        if len(prompts) == 2:
            return '{"facts": ["receipt signed"]}'
        assert json.loads(payload)["extractor"]["facts"] == ["receipt signed"]
        return "sample memo"
    assert run_supervisor_pipeline("receipt", worker=worker) == "sample memo"
    assert prompts.count(SUPERVISOR_SYSTEM) == 2


def test_domain_supervisors_aggregate_worker_results(monkeypatch):
    def worker(prompt, message):
        if prompt == hierarchy.DOMAIN_SUPERVISOR_SYSTEM:
            reports = json.loads(message)
            assert all("style" in r and "correctness" in r for r in reports)
            return [r["file"] for r in reports]
        return {"issues": []}
    monkeypatch.setattr(hierarchy, "run_worker", worker)
    assert hierarchy.review_domains({"A": {"x": "a"}, "B": {"y": "b"}}) == {"A": ["x"], "B": ["y"]}
