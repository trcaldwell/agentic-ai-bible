# Chapter 21 — Three Deep Case Studies

From this directory:

```sh
python support.py
python research.py
python alerts.py
```

Python 3.11 or 3.12 is sufficient. The shared controller is [agent_loop.py](agent_loop.py). Each invocation of alerts.py creates a new temporary database.

## Expected output

```text
30 DRAFT eligible A17 order/policy/finish
31 DRAFT outside window A17 order/policy/finish
None REVIEW invalid order age order/policy/finish

HOLD one origin release/bulletin/finish
BRIEF 18 depots [release-7, survey-2] release/bulletin/finish
REVIEW conflicting counts release/bulletin/finish

e7 QUEUE new sample/rule/finish
e7 QUEUE existing sample/rule/finish
e8 CLOSE below threshold sample/rule/finish
```

## Local model

Start Ollama with a downloaded local model and check its tag with ollama list.
Run python support.py MODEL_TAG with that tag. research.py and alerts.py
accept the same optional argument. Tool order and outcomes can vary.
The program uses POST http://127.0.0.1:11434/api/chat.

The two ch21_ prefixed listings are hosted examples from the earlier edition.
