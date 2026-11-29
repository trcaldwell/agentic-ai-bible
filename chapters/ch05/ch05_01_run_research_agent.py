"""
Chapter 5 — LLMs as Reasoning Engines — Example 1
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/agentic-ai-bible/code
 
Setup:
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
 
Run:
python ch05_01_run_research_agent.py
"""
# ch05_model_profile.py
# Profiles Claude Haiku 5.5, Claude Sonnet 5.5 and Claude Opus 5.5.
# (Haiku 3.5 and Opus 4.1, used originally, are retired.)
# Requires: anthropic>=0.49, tavily-python>=0.5

import time
import json
import anthropic
from tavily import TavilyClient
from typing import Any, Callable
from dotenv import load_dotenv
load_dotenv()

# Models to profile on the same task (latency / tokens / quality).
MODELS = [
    "claude-haiku-5-5",   # small, fast, cheap
    "claude-sonnet-5-5",  # mid-tier, balanced
    # "claude-opus-5-5",    # frontier, expensive
]

# Single tool exposed to the model; executed via Tavily below.
TOOL_SCHEMAS = [
    {
        "name": "search_news",
        "description": (
            "Search recent news articles about a company. "
            "Returns a list of articles with title, date, and summary."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query string"},
                "days_back": {"type": "integer", "description": "How many days back to search (max 90)"},
            },
            "required": ["query", "days_back"],
        },
    }
]

# Output contract, injected into the system prompt.
OUTPUT_SCHEMA = {
    "events": [
        {
            "event_type": "string",
            "date": "YYYY-MM-DD",
            "financial_impact": "string (e.g. '$2.3B write-down')",
            "summary": "string (one sentence, max 30 words)",
        }
    ]
}

def search_news(query: str, days_back: int) -> list:
    # Tool implementation; the loop runs it when the model emits a tool_use for it.
    return TavilyClient().search(
        query=query,
        topic="news",  # `days` only applies to the news topic
        max_results=5,
        days=min(int(days_back), 90),
    )["results"]

# Tool name (as the model sees it) -> Python function.
TOOL_FUNCS: dict[str, Callable[..., Any]] = {
    "search_news": search_news,
}

def run_research_agent(model: str, company: str) -> dict:
    client = anthropic.Anthropic()
    tavily = TavilyClient()
    messages = []  # conversation = agent state
    start = time.time()
    input_tokens = 0
    output_tokens = 0

    system = (
        "You are a financial research assistant. "
        "When asked about a company, use the search_news tool to retrieve relevant articles, "
        "then identify the three most financially significant events in the past 90 days. "
        f"Return ONLY a valid JSON object matching this schema: {json.dumps(OUTPUT_SCHEMA)}"
    )
    messages.append({"role": "user", "content": f"Research recent financial news about {company}."})

    # Agent loop: model reasons -> calls tools -> sees results -> repeats until done.
    for _ in range(8):  # ① iteration budget caps the loop
        response = client.messages.create(
            model=model,
            max_tokens=16000,
            system=system,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )
        input_tokens += response.usage.input_tokens
        output_tokens += response.usage.output_tokens

        if response.stop_reason == "end_turn":  # ② model decided it was done
            # Try to parse the final answer; success exits the loop.
            for block in response.content:
                if hasattr(block, "text"):
                    try:
                        result = json.loads(block.text)
                        elapsed = time.time() - start
                        return {
                            "model": model,
                            "result": result,
                            "latency_s": round(elapsed, 2),
                            "input_tokens": input_tokens,
                            "output_tokens": output_tokens,
                        }
                    except json.JSONDecodeError:
                        pass  # will loop and self-correct
            break

        tool_calls = [b for b in response.content if b.type == "tool_use"]
        if not tool_calls:  # neither done nor acting: stop
            break

        messages.append({"role": "assistant", "content": response.content})
        tool_results = []
        for call in tool_calls:  # ③ execute all tool calls returned in this step
            articles = TOOL_FUNCS[call.name](**call.input)
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": call.id,
                "content": json.dumps(articles),
            })
        messages.append({"role": "user", "content": tool_results})

    return {"model": model, "result": None, "error": "loop exhausted"}

if __name__ == '__main__':
    import os
    # Profile each model on the same company.
    for m in MODELS:
        print(json.dumps(run_research_agent(m, 'Nvidia'), indent=2))
