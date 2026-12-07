"""
Chapter 9 — Model Context Protocol — Example 1
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/trcaldwell/agentic-ai-bible
See this directory’s README.md for setup and listing notes.
"""
import json

FRAMES = [
    {"jsonrpc": "2.0", "id": "abc123", "result": {"content": [
        {"type": "text", "text": json.dumps({"success": True})}]}},
    {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"},
]

if __name__ == "__main__":
    for frame in FRAMES:
        print("data:", json.dumps(frame), end="\n\n")
