def run(goal, tools, decide, choose, budget=4):
    seen, trace = {}, []
    for _ in range(budget):
        actions = [key for key in tools if key not in seen] + ["finish"]
        try:
            action = choose(goal, actions, seen)
        except (OSError, ValueError, KeyError, TypeError, IndexError):
            return "REVIEW planner error", trace
        if not isinstance(action, str) or action not in actions:
            return "REVIEW invalid action", trace
        trace.append(action)
        if action == "finish":
            return decide(seen), trace
        try:
            seen[action] = tools[action]()
        except (OSError, ValueError, KeyError):
            return "REVIEW tool error", trace
    return "REVIEW budget", trace


def replay(*actions):
    steps = iter(actions)
    return lambda goal, choices, seen: next(steps, "finish")


import json
from urllib.request import Request, urlopen

def local_planner(model):
    def choose(goal, actions, seen):
        task = {"goal": goal, "choices": actions, "evidence": seen}
        prompt = ('Choose an available action. Read useful evidence '
                  'before finish. Return {"action": "name"}.\n')
        message = {"role": "user", "content": prompt + json.dumps(task)}
        body = {"model": model, "messages": [message], "format": "json",
                "stream": False, "options": {"temperature": 0}}
        req = Request("http://127.0.0.1:11434/api/chat",
                      data=json.dumps(body).encode(),
                      headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=60) as response:
            reply = json.load(response)["message"]["content"]
        return json.loads(reply)["action"]
    return choose
