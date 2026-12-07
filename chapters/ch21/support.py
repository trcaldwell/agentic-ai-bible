import sys
from agent_loop import replay, run


def assess(age, choose):
    tools = {"order": lambda: {"age_days": age, "order_id": "A17"},
             "policy": lambda: {"limit_days": 30, "revision": "R3"}}

    def decide(seen):
        if "order" not in seen:
            return "REVIEW missing evidence"
        days = seen["order"]["age_days"]
        if days is None or days < 0:
            return "REVIEW invalid order age"
        if "policy" not in seen:
            return "REVIEW missing evidence"
        if days <= seen["policy"]["limit_days"]:
            return "DRAFT eligible A17"
        return "DRAFT outside window A17"

    return run("Check return eligibility for A17.", tools, decide, choose)


if len(sys.argv) > 1:
    from agent_loop import local_planner

if __name__ == "__main__":
    for age in (30, 31, None):
        choose = (local_planner(sys.argv[1]) if len(sys.argv) > 1
                  else replay("order", "policy", "finish"))
        result, trace = assess(age, choose)
        print(age, result, "/".join(trace))
