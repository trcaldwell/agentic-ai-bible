"""
Chapter 6 — Tool Use and Function Calling — Example 1
The Agentic AI Bible (Revised & Expanded Edition 2026)
Companion repository: github.com/trcaldwell/agentic-ai-bible
See this directory’s README.md for setup and listing notes.
"""
EMAIL_TOOL = {
    "name": "send_email",
    "description": "Send an email to a customer. Required field: recipient email address.",
    "input_schema": {
        "type": "object",
        "properties": {
            "recipient": {
                "type": "string",
                "description": "The customer's email address."
            },
            "subject": {"type": "string"},
            "body": {"type": "string"}
        },
        "required": ["recipient", "subject", "body"]
    }
}
if __name__ == "__main__":
    import json
    print(json.dumps(EMAIL_TOOL, indent=2))
