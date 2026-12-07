# The Agentic AI Bible

Companion examples for the revised paperback by **Thomas R. Caldwell**.

## Start with a working agent loop

From the repository root, run these commands with Python 3.11 or 3.12. All three cases use synthetic data and the Python standard library. The default runs need no account, network or API key.

```sh
python chapters/ch21/support.py
python chapters/ch21/research.py
python chapters/ch21/alerts.py
```

| Paperback | Reader exercise | What to check |
| --- | --- | --- |
| Case 1. Can support draft a return approval? | Return eligibility | At 30 days the order qualifies. At 31 it falls outside the window. |
| Case 2. Do two reports actually corroborate a claim? | Source corroboration | Two publications quoting one release count as one origin. |
| Case 3. Can the alert worker survive a redelivery? | Alert redelivery | Two deliveries of e7 produce one SQLite queue row. |

See the [Chapter 21 instructions](chapters/ch21/README.md) for all nine expected outputs and the optional Ollama adapter.

## Find a listing

Use the [chapter directories](chapters) and the [paperback filename guide](PAPERBACK.md). Chapter directories include offline demonstrations, integration examples and excerpts. Hosted listings may need provider credentials, an available model and the external services described in the chapter. Appendix D contains usage notes from the earlier edition.

## Run the checks

Create and activate a virtual environment, then run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m compileall -q chapters appendix_d tests
python -m pytest -q
```

GitHub Actions runs the offline checks on Python 3.11 and 3.12. The suite covers the returns state machine, multi-agent coordination, required and optional pipeline stages, and the nine printed Chapter 21 outcomes. Live model, database and browser integrations require separate setup.

## License

The code examples are MIT licensed. Book text and diagrams are copyright Thomas R. Caldwell.
