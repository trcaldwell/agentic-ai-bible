"""
Chapter 11 — Multi-Agent Systems — Example 1
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/trcaldwell/agentic-ai-bible
See this directory’s README.md for setup and listing notes.
"""
# ch11_supervisor_worker.py
# Tested against Claude Sonnet 4.6, Anthropic SDK 0.49.0, April 2026.
# Requires: anthropic>=0.49

import json
import anthropic



EXTRACTOR_SYSTEM = """You are a legal document analyst.
Given a document excerpt, extract key facts relevant to the case.
Output a JSON object: {"facts": [{"fact": "...", "source": "...", "relevance": "high|medium|low"}]}
Be specific and cite the source location for each fact."""

RESEARCHER_SYSTEM = """You are a legal research specialist.
Given a list of case facts, identify the most relevant legal precedents and principles.
Output a JSON object: {"precedents": [{"name": "...", "relevance": "...", "principle": "..."}]}"""

WRITER_SYSTEM = """You are a legal memo writer.
Given extracted facts and relevant precedents, draft a concise case summary memo.
The memo should be 3-5 paragraphs, structured as: Background, Key Facts, Relevant Precedents, Analysis."""

SUPERVISOR_SYSTEM = """Choose the next specialist from allowed. Extract first.
Request research only when it would help the memo. Choose writer to finish.
Return one JSON object with the key next and the chosen worker name."""

def run_worker(system: str, user_message: str, model: str = "claude-sonnet-4-6-20250514") -> str:
    """Run a single worker agent and return its output."""
    response = anthropic.Anthropic().messages.create(
        model=model,
        max_tokens=2048,
        system=system,
        messages=[{"role": "user", "content": user_message}],
    )
    return response.content[0].text

def run_supervisor_pipeline(document_text: str, *, worker=None) -> str:
    """Let the supervisor choose a permitted worker from the evidence so far."""
    worker = worker or run_worker
    state = {"document": document_text[:4000]}
    roles = {"extractor": EXTRACTOR_SYSTEM, "researcher": RESEARCHER_SYSTEM,
             "writer": WRITER_SYSTEM}
    for _ in range(3):
        if "extractor" not in state:
            allowed = ["extractor"]
        elif "researcher" not in state:
            allowed = ["researcher", "writer"]
        else:
            allowed = ["writer"]
        request = json.dumps({"allowed": allowed, "state": state})
        decision = json.loads(worker(SUPERVISOR_SYSTEM, request))
        role = decision.get("next")
        if role not in allowed:
            raise ValueError(f"Supervisor selected an unavailable worker: {role!r}")
        result = worker(roles[role], json.dumps(state))
        if role == "writer":
            return result
        state[role] = json.loads(result)
    raise RuntimeError("Supervisor exceeded its dispatch budget")


if __name__ == "__main__":
    print(run_supervisor_pipeline("Illustrative record: delivery accepted on 4 May."))
