# Chapter 1 — Exercise notes

1. A fixed sequence of lookup, calculation and notification is Level 0 when each step is scripted. If a model selects which tool to call after reading the previous result, inspect that trace against Level 2. Name the decision the model controls.
2. One workable definition is a system that chooses a next action from observations and a goal, acts, and can revise or stop. Compare traces for a chatbot, fixed pipeline and tool-using loop.
3. For an overdue invoice reminder with an exact due date and approved wording, a scheduled query and template suffice. Model calls add variable wording and cost without resolving any ambiguity in this task.
4. Bind the order to the authenticated customer, compare the policy revision to the order date, and test the boundary before enabling writes. A product-name match alone cannot authorize a refund.
