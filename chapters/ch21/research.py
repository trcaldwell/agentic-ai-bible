import sys
from agent_loop import replay, run


def brief(second_origin, second_value, choose):
    tools = {"release": lambda: ["release-7", 18],
             "bulletin": lambda: [second_origin, second_value]}

    def decide(seen):
        if set(seen) != set(tools):
            return "REVIEW incomplete search"
        origins = {origin for origin, value in seen.values()}
        values = {value for origin, value in seen.values()}
        if len(values) != 1:
            return "REVIEW conflicting counts"
        if len(origins) < 2:
            return "HOLD one origin"
        cites = ", ".join(sorted(origins))
        return f"BRIEF {values.pop()} depots [{cites}]"

    return run("Verify the number of open depots.", tools, decide, choose)


if len(sys.argv) > 1:
    from agent_loop import local_planner

if __name__ == "__main__":
    for origin, value in [("release-7", 18), ("survey-2", 18),
                          ("survey-2", 21)]:
        choose = (local_planner(sys.argv[1]) if len(sys.argv) > 1
                  else replay("release", "bulletin", "finish"))
        result, trace = brief(origin, value, choose)
        print(result, "/".join(trace))
