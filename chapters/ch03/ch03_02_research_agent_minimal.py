"""
Chapter 3 — Anatomy of an Agent — Example 2
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/trcaldwell/agentic-ai-bible
See this directory’s README.md for setup and listing notes.
"""

# Agent loop diagram (ASCII art):
_DIAGRAM = """
                    +----------------------+
                    |   SYSTEM PROMPT      |
                    |   + TASK DESCRIPTION |
                    +----------+-----------+
                               |
                               v
      +--------+        +-------------+        +--------------+
      | MEMORY |<------>|    MODEL    |<------>| TOOL SCHEMAS |
      | (ctx)  |        |  (LLM call) |        +------+-------+
      +--------+        +------+------+               |
                               |                      |
                  text or tool |  v emitted           |
                               v                      v
                        +-------------+       +---------------+
                        |     LOOP    +------>|  TOOL RUNTIME |
                        | (this iter) |<------+   (executes)  |
                        +------+------+       +---------------+
                               |
                               | tool_result appended to memory
                               v
                        +--------------+
                        | TERMINATION  |
                        |  CHECK       |--- final_answer? -> return
                        +------+-------+
                               |
                               v
                        (loop again)
"""

if __name__ == '__main__':
    print(_DIAGRAM)
