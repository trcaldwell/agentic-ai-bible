# Paperback chapter and filename guide

Use this guide with the unnumbered section headings in the paperback and Kindle editions. All paths start at the repository root.

| Chapter | Manuscript title | Companion material |
| --- | --- | --- |
| 1 | What Agentic AI Actually Is (and Isn't) | [Exercise notes](chapters/ch01/solutions.md) |
| 2 | A Short, Honest History of Agents | [Exercise notes](chapters/ch02/solutions.md) |
| 3 | The Anatomy of an Agent | [Chapter listings](chapters/ch03/README.md) |
| 4 | When Not to Build an Agent | Reading and exercises in the manuscript. |
| 5 | LLMs as Reasoning Engines | [Chapter listings](chapters/ch05/README.md) |
| 6 | Tool Use and Function Calling | [Chapter listings](chapters/ch06/README.md) |
| 7 | Memory: Short-term, Long-term, Episodic, Semantic | [Chapter listings](chapters/ch07/README.md) |
| 8 | Planning and Decomposition | [Chapter listings](chapters/ch08/README.md) |
| 9 | Model Context Protocol | [Chapter listings](chapters/ch09/README.md) |
| 10 | Single-Agent Patterns | [Chapter listings](chapters/ch10/README.md) |
| 11 | Multi-Agent Systems | [Chapter listings](chapters/ch11/README.md) |
| 12 | Human-in-the-Loop and Human-on-the-Loop | [Chapter listings](chapters/ch12/README.md) |
| 13 | Long-Running and Asynchronous Agents | [Chapter listings](chapters/ch13/README.md) |
| 14 | Observability, Tracing, and Evaluation | [Chapter listings](chapters/ch14/README.md) |
| 15 | Safety, Alignment, and Guardrails | [Chapter listings](chapters/ch15/README.md) |
| 16 | Security: Prompt Injection, Tool Abuse, Data Exfiltration, Sandboxing | [Chapter listings](chapters/ch16/README.md) |
| 17 | Cost, Latency, and Performance Engineering | [Chapter listings](chapters/ch17/README.md) |
| 18 | Deployment Patterns and SRE for Agents | [Chapter listings](chapters/ch18/README.md) |
| 19 | Computer-Use and Browser Agents | [Chapter listings](chapters/ch19/README.md) |
| 20 | Coding Agents: How Claude Code, Cursor, and Devin Actually Work | [Chapter listings](chapters/ch20/README.md) |
| 21 | Three Deep Case Studies | [Chapter listings](chapters/ch21/README.md) |
| 22 | What Comes Next | Outlook chapter in the manuscript. |

Appendices A, B, C and E contain setup instructions and reference material in the book. Appendix D contains design excerpts. Its [archived usage notes](appendix_d/production_research_agent.py) illustrate a historical command line. The [Chapter 21 research case](chapters/ch21/research.py) is runnable offline.

## Earlier printing filenames

Earlier printings used working names. The tables below link those names to the corresponding listing or identify a print-only example.

## Chapter 3 — The Anatomy of an Agent

| Printed filename | Repository listing |
| --- | --- |
| `ch03_01_web_search.py` | [ch03_01_web_search.py](chapters/ch03/ch03_01_web_search.py) |
| `ch03_02_example_02.py` | [ch03_02_research_agent_minimal.py](chapters/ch03/ch03_02_research_agent_minimal.py) |
| `ch03_03_search_web.py` | [ch03_03_search_web.py](chapters/ch03/ch03_03_search_web.py) |

## Chapter 5 — LLMs as Reasoning Engines

| Printed filename | Repository listing |
| --- | --- |
| `ch05_01_classify_relevance.py` | [ch05_02_classify_relevance.py](chapters/ch05/ch05_02_classify_relevance.py) |
| `ch05_01_run_research_agent.py` | [ch05_01_run_research_agent.py](chapters/ch05/ch05_01_run_research_agent.py) |
| `ch05_02_classify_relevance.py` | [ch05_02_classify_relevance.py](chapters/ch05/ch05_02_classify_relevance.py) |

## Chapter 6 — Tool Use and Function Calling

| Printed filename | Repository listing |
| --- | --- |
| `ch06_01_example_01.py` | [ch06_02_tool_result.py](chapters/ch06/ch06_02_tool_result.py) |
| `ch06_03_search_orders_by_product.py` | [Product search](chapters/ch06/ch06_03_search_orders_by_product.py) or [typed order and refund example](chapters/ch06/ch06_04_order_info.py), depending on the excerpt. |

## Chapter 7 — Memory: Short-term, Long-term, Episodic, Semantic

| Printed filename | Repository listing |
| --- | --- |
| `ch07_01_query_competitors.py` | [ch07_01_query_competitors.py](chapters/ch07/ch07_01_query_competitors.py) |
| `ch07_01_retrieve_episodic.py` | [ch07_02_retrieve_episodic.py](chapters/ch07/ch07_02_retrieve_episodic.py) |
| `ch07_02_retrieve_episodic.py` | [ch07_02_retrieve_episodic.py](chapters/ch07/ch07_02_retrieve_episodic.py) |
| `ch07_03_doc_id.py` | [ch07_03_chromadb_memory.py](chapters/ch07/ch07_03_chromadb_memory.py) |

## Chapter 8 — Planning and Decomposition

| Printed filename | Repository listing |
| --- | --- |
| `ch08_01_CompanyEvent.py` | [ch08_01_company_event.py](chapters/ch08/ch08_01_company_event.py) |
| `ch08_01_company_event.py` | [ch08_01_company_event.py](chapters/ch08/ch08_01_company_event.py) |
| `ch08_02_run_tests.py` | [ch08_02_run_tests.py](chapters/ch08/ch08_02_run_tests.py) |
| `ch08_03_create_plan.py` | [ch08_03_create_plan.py](chapters/ch08/ch08_03_create_plan.py) |
| `ch08_03_plan_execute.py` | [ch08_03_create_plan.py](chapters/ch08/ch08_03_create_plan.py) |
| `ch08_04_StageStatus.py` | [ch08_04_stage_status.py](chapters/ch08/ch08_04_stage_status.py) |
| `ch08_04_stage_status.py` | [ch08_04_stage_status.py](chapters/ch08/ch08_04_stage_status.py) |

## Chapter 9 — Model Context Protocol

| Printed filename | Repository listing |
| --- | --- |
| `ch09_01_example_01.py` | [ch09_02_mcp_server.py](chapters/ch09/ch09_02_mcp_server.py) |
| `ch09_02_list_tools.py` | [ch09_03_mcp_client.py](chapters/ch09/ch09_03_mcp_client.py) |
| `ch09_03_mcp_tool_to_anthropic.py` | [Tavily search server](chapters/ch09/ch09_04_mcp_tool_to_anthropic.py) |
| `ch09_04_list_tools.py` | [ch09_04_mcp_tool_to_anthropic.py](chapters/ch09/ch09_04_mcp_tool_to_anthropic.py) |

## Chapter 10 — Single-Agent Patterns

| Printed filename | Repository listing |
| --- | --- |
| `ch10_01_RequestClass.py` | [ch10_01_request_class.py](chapters/ch10/ch10_01_request_class.py) |
| `ch10_01_request_class.py` | [ch10_01_request_class.py](chapters/ch10/ch10_01_request_class.py) |
| `ch10_02_onboarding_step.py` | [ch10_03_onboarding_step.py](chapters/ch10/ch10_03_onboarding_step.py) |
| `ch10_02_validate_response.py` | [ch10_02_validate_response.py](chapters/ch10/ch10_02_validate_response.py) |
| `ch10_03_OnboardingStep.py` | [ch10_03_onboarding_step.py](chapters/ch10/ch10_03_onboarding_step.py) |
| `ch10_03_return_step.py` | [ch10_05_returns_step_machine.py](chapters/ch10/ch10_05_returns_step_machine.py) |
| `ch10_04_build_scratchpad_message.py` | [ch10_04_build_scratchpad_message.py](chapters/ch10/ch10_04_build_scratchpad_message.py) |
| `ch10_04_test_step_sequence_enforcement.py` | [ch10_06_test_step_sequence_enforcement.py](chapters/ch10/ch10_06_test_step_sequence_enforcement.py) |
| `ch10_05_ReturnStep.py` | [ch10_05_returns_step_machine.py](chapters/ch10/ch10_05_returns_step_machine.py) |
| `ch10_06_make_user_msg.py` | [ch10_06_test_step_sequence_enforcement.py](chapters/ch10/ch10_06_test_step_sequence_enforcement.py) |

## Chapter 11 — Multi-Agent Systems

| Printed filename | Repository listing |
| --- | --- |
| `ch11_01_ch11supervisorworkerpy.py` | [ch11_01_supervisor_worker.py](chapters/ch11/ch11_01_supervisor_worker.py) |
| `ch11_01_run_worker.py` | [ch11_01_supervisor_worker.py](chapters/ch11/ch11_01_supervisor_worker.py) |
| `ch11_02_fact.py` | [ch11_02_pipeline_typed.py](chapters/ch11/ch11_02_pipeline_typed.py) |
| `ch11_03_domain_supervisor.py` | [ch11_05_domain_supervisor.py](chapters/ch11/ch11_05_domain_supervisor.py) |
| `ch11_03_run_debate.py` | [ch11_03_run_debate.py](chapters/ch11/ch11_03_run_debate.py) |
| `ch11_04_run_swarm.py` | [ch11_04_run_swarm.py](chapters/ch11/ch11_04_run_swarm.py) |
| `ch11_04_stage_metrics.py` | [ch11_07_legal_pipeline_production.py](chapters/ch11/ch11_07_legal_pipeline_production.py) |
| `ch11_05_review_file.py` | [ch11_05_domain_supervisor.py](chapters/ch11/ch11_05_domain_supervisor.py) |
| `ch11_05_test_pipeline_happy_path.py` | [ch11_08_test_legal_pipeline.py](chapters/ch11/ch11_08_test_legal_pipeline.py) |
| `ch11_06_agent_message.py` | [ch11_09_agent_message.py](chapters/ch11/ch11_09_agent_message.py) |
| `ch11_06_shared_infrastructure.py` | [ch11_06_shared_state.py](chapters/ch11/ch11_06_shared_state.py) |
| `ch11_07_supervisor_worker.py` | [ch11_07_legal_pipeline_production.py](chapters/ch11/ch11_07_legal_pipeline_production.py) |
| `ch11_08_production_test_suite.py` | [ch11_08_test_legal_pipeline.py](chapters/ch11/ch11_08_test_legal_pipeline.py) |
| `ch11_09_agent_communication_protocols.py` | [ch11_09_agent_message.py](chapters/ch11/ch11_09_agent_message.py) |

## Chapter 12 — Human-in-the-Loop and Human-on-the-Loop

| Printed filename | Repository listing |
| --- | --- |
| `ch12_01_HumanReviewRequest.py` | [ch12_01_human_review_request.py](chapters/ch12/ch12_01_human_review_request.py) |
| `ch12_01_human_review_request.py` | [ch12_01_human_review_request.py](chapters/ch12/ch12_01_human_review_request.py) |
| `ch12_02_AgentRunState.py` | [ch12_02_agent_run_state.py](chapters/ch12/ch12_02_agent_run_state.py) |
| `ch12_02_agent_run_state.py` | [ch12_02_agent_run_state.py](chapters/ch12/ch12_02_agent_run_state.py) |
| `ch12_03_review_queue_page.py` | [ch12_03_review_queue_page.py](chapters/ch12/ch12_03_review_queue_page.py) |
| `ch12_04_log_event.py` | [ch12_04_hotl_monitor.py](chapters/ch12/ch12_04_hotl_monitor.py) |
| `ch12_05_ReviewRecord.py` | [ch12_05_review_record.py](chapters/ch12/ch12_05_review_record.py) |
| `ch12_05_review_record.py` | [ch12_05_review_record.py](chapters/ch12/ch12_05_review_record.py) |
| `ch12_06_HITLRequest.py` | [ch12_06_hitl_request.py](chapters/ch12/ch12_06_hitl_request.py) |
| `ch12_06_h_i_t_l_request.py` | [ch12_06_hitl_request.py](chapters/ch12/ch12_06_hitl_request.py) |

## Chapter 13 — Long-Running and Asynchronous Agents

| Printed filename | Repository listing |
| --- | --- |
| `ch13_01_Checkpoint.py` | [ch13_01_checkpoint.py](chapters/ch13/ch13_01_checkpoint.py) |
| `ch13_01_checkpoint.py` | [ch13_01_checkpoint.py](chapters/ch13/ch13_01_checkpoint.py) |
| `ch13_02_run_research_stage.py` | [ch13_02_run_research_stage.py](chapters/ch13/ch13_02_run_research_stage.py) |
| `ch13_03_web_search.py` | [ch13_03_web_search.py](chapters/ch13/ch13_03_web_search.py) |
| `ch13_04_idempotent_write_tracker.py` | [ch13_04_make_idempotency_key.py](chapters/ch13/ch13_04_make_idempotency_key.py) |
| `ch13_04_make_idempotency_key.py` | [ch13_04_make_idempotency_key.py](chapters/ch13/ch13_04_make_idempotency_key.py) |
| `ch13_05_generate_progress_events.py` | [ch13_05_generate_progress_events.py](chapters/ch13/ch13_05_generate_progress_events.py) |

## Chapter 14 — Observability, Tracing, and Evaluation

| Printed filename | Repository listing |
| --- | --- |
| `ch14_01_setup_tracing.py` | [ch14_01_setup_tracing.py](chapters/ch14/ch14_01_setup_tracing.py) |
| `ch14_02_quality_dimension.py` | [ch14_02_quality_dimension.py](chapters/ch14/ch14_02_quality_dimension.py) |
| `ch14_03_agent_run.py` | [ch14_03_agent_run.py](chapters/ch14/ch14_03_agent_run.py) |
| `ch14_04_call_subordinate_agent.py` | [ch14_04_call_subordinate_agent.py](chapters/ch14/ch14_04_call_subordinate_agent.py) |
| `ch14_05_implementation.py` | The dashboard SQL is printed in “Cost Attribution and Operational Dashboards.” |
| `ch14_05_llm_call_with_span.py` | [ch14_05_llm_call_with_span.py](chapters/ch14/ch14_05_llm_call_with_span.py) |

## Chapter 15 — Safety, Alignment, and Guardrails

| Printed filename | Repository listing |
| --- | --- |
| `ch15_01_GuardrailDecision.py` | [ch15_01_guardrail_decision.py](chapters/ch15/ch15_01_guardrail_decision.py) |
| `ch15_01_guardrail_decision.py` | [ch15_01_guardrail_decision.py](chapters/ch15/ch15_01_guardrail_decision.py) |
| `ch15_02_OutputGuardrailResult.py` | [ch15_02_output_guardrail_result.py](chapters/ch15/ch15_02_output_guardrail_result.py) |
| `ch15_02_output_guardrail_result.py` | [ch15_02_output_guardrail_result.py](chapters/ch15/ch15_02_output_guardrail_result.py) |
| `ch15_03_handle_user_request.py` | [ch15_03_handle_user_request.py](chapters/ch15/ch15_03_handle_user_request.py) |

## Chapter 16 — Security: Prompt Injection, Tool Abuse, Data Exfiltration, Sandboxing

| Printed filename | Repository listing |
| --- | --- |
| `ch16_01_injection_signal.py` | [ch16_01_injection_signal.py](chapters/ch16/ch16_01_injection_signal.py) |
| `ch16_02_execution_result.py` | [ch16_02_execution_result.py](chapters/ch16/ch16_02_execution_result.py) |
| `ch16_03_get_secret_cached.py` | [ch16_03_secret_cached.py](chapters/ch16/ch16_03_secret_cached.py) |
| `ch16_04_detect_injection.py` | [ch16_04_detect_injection.py](chapters/ch16/ch16_04_detect_injection.py) |

## Chapter 17 — Cost, Latency, and Performance Engineering

| Printed filename | Repository listing |
| --- | --- |
| `ch17_01_CacheStats.py` | [ch17_01_cache_stats.py](chapters/ch17/ch17_01_cache_stats.py) |
| `ch17_01_cache_stats.py` | [ch17_01_cache_stats.py](chapters/ch17/ch17_01_cache_stats.py) |
| `ch17_02_summarize_document_async.py` | [ch17_02_summarize_document_async.py](chapters/ch17/ch17_02_summarize_document_async.py) |
| `ch17_03_get_encoder.py` | [ch17_03_get_encoder.py](chapters/ch17/ch17_03_get_encoder.py) |
| `ch17_04_agent_stream.py` | [ch17_04_agent_stream.py](chapters/ch17/ch17_04_agent_stream.py) |

## Chapter 18 — Deployment Patterns and SRE for Agents

| Printed filename | Repository listing |
| --- | --- |
| `ch18_01_CanaryConfig.py` | [ch18_01_canary_config.py](chapters/ch18/ch18_01_canary_config.py) |
| `ch18_01_canary_config.py` | [ch18_01_canary_config.py](chapters/ch18/ch18_01_canary_config.py) |
| `ch18_02_liveness.py` | [ch18_02_liveness.py](chapters/ch18/ch18_02_liveness.py) |
| `ch18_03_kubernetes_deployment_for_the_investment.py` | The Kubernetes deployment manifest is a printed configuration excerpt. |

## Chapter 19 — Computer-Use and Browser Agents

| Printed filename | Repository listing |
| --- | --- |
| `ch19_01_capture_screenshot.py` | [ch19_01_capture_screenshot.py](chapters/ch19/ch19_01_capture_screenshot.py) |
| `ch19_02_PricingResult.py` | [ch19_02_pricing_result.py](chapters/ch19/ch19_02_pricing_result.py) |
| `ch19_02_pricing_result.py` | [ch19_02_pricing_result.py](chapters/ch19/ch19_02_pricing_result.py) |

## Chapter 20 — Coding Agents: How Claude Code, Cursor, and Devin Actually Work

| Printed filename | Repository listing |
| --- | --- |
| `ch20_01_extract_python_symbols.py` | [ch20_01_extract_python_symbols.py](chapters/ch20/ch20_01_extract_python_symbols.py) |
| `ch20_02_execute_tool.py` | [ch20_02_execute_tool.py](chapters/ch20/ch20_02_execute_tool.py) |
| `ch20_02_implementation.py` | [ch20_02_execute_tool.py](chapters/ch20/ch20_02_execute_tool.py) |
| `ch20_03_SandboxResult.py` | [ch20_03_run_in_sandbox.py](chapters/ch20/ch20_03_run_in_sandbox.py) |
| `ch20_03_run_in_sandbox.py` | [ch20_03_run_in_sandbox.py](chapters/ch20/ch20_03_run_in_sandbox.py) |

## Chapter 21 — Three Deep Case Studies

The new paperback prints [the three standalone cases](chapters/ch21/README.md).
