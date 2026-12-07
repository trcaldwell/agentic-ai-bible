import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from agent_loop import replay, run


def triage(db, event, errors, choose):
    tools = {"sample": lambda: {"errors": errors, "requests": 200},
             "rule": lambda: {"min_percent": 5}}

    def decide(seen):
        if set(seen) != set(tools):
            return "REVIEW incomplete triage"
        sample = seen["sample"]
        if 100 * sample["errors"] < (
                seen["rule"]["min_percent"] * sample["requests"]):
            return "CLOSE below threshold"
        with sqlite3.connect(db) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS queue "
                         "(event TEXT PRIMARY KEY)")
            row = conn.execute("INSERT INTO queue VALUES (?) "
                               "ON CONFLICT(event) DO NOTHING", (event,))
            return "QUEUE new" if row.rowcount else "QUEUE existing"

    return run("Triage the checkout error alert.", tools, decide, choose)


if len(sys.argv) > 1:
    from agent_loop import local_planner

if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        db = Path(folder) / "alerts.sqlite"
        for event, errors in [("e7", 10), ("e7", 10), ("e8", 9)]:
            choose = (local_planner(sys.argv[1]) if len(sys.argv) > 1
                      else replay("sample", "rule", "finish"))
            result, trace = triage(db, event, errors, choose)
            print(event, result, "/".join(trace))
