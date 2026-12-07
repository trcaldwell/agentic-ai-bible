"""
Chapter 14 — Observability, Tracing, and Evaluation — Example 4
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/trcaldwell/agentic-ai-bible
See this directory’s README.md for setup and listing notes.
"""
# Tested with Python 3.11, opentelemetry-sdk==1.22.0, requests==2.31.0
# Trace context propagation for multi-agent systems

from opentelemetry import trace, propagate
from opentelemetry.propagators.textmap import DefaultTextMapPropagator
import requests

tracer = trace.get_tracer(__name__)
propagator = DefaultTextMapPropagator()


def call_subordinate_agent(
    agent_url: str,
    task: dict,
    parent_run_id: str,
) -> dict:
    """Call a subordinate agent and propagate the current trace context.
    
    The subordinate agent receives the traceparent header and attaches
    all of its spans as children of the current span, creating a unified
    trace tree across both agents.
    """
    headers = {"Content-Type": "application/json"}
    
    # Inject the current trace context into the outgoing HTTP headers
    # This adds the W3C traceparent and tracestate headers automatically
    with tracer.start_as_current_span("agent.call_subordinate") as span:
        span.set_attributes({
            "agent.subordinate_url": agent_url,
            "agent.parent_run_id": parent_run_id,
            "agent.task_type": task.get("type", "unknown"),
        })
        
        # Inject propagation headers
        propagate.inject(headers)
        
        response = requests.post(
            f"{agent_url}/run",
            json={"task": task, "parent_run_id": parent_run_id},
            headers=headers,
            timeout=300,
        )
        response.raise_for_status()
        
        result = response.json()
        span.set_attributes({
            "agent.subordinate_run_id": result.get("run_id", ""),
            "agent.subordinate_cost_usd": result.get("cost_usd", 0),
            "agent.subordinate_turns": result.get("turns", 0),
        })
        
        return result


def receive_task_with_context(request_headers: dict, task: dict) -> str:
    """Entry point for a subordinate agent that extracts and continues a trace.
    
    Call this at the beginning of every agent invocation that accepts
    HTTP requests to ensure spans are attached to the correct parent.
    """
    # Extract the trace context from incoming headers
    context = propagate.extract(request_headers)
    
    # All spans created within this block will be children of the caller's span
    with tracer.start_as_current_span(
        "agent.subordinate_run",
        context=context
    ) as span:
        span.set_attributes({
            "agent.task_type": task.get("type", "unknown"),
        })
        
        # Execute the actual agent work here
        result = "Subordinate agent result"
        return result
if __name__ == "__main__":
    print(receive_task_with_context({}, {"task": "fixture"}))
