"""Section 11.8. Required and optional stages with per-stage measurements.

Worker functions receive the available evidence and return (output, input_tokens).
The demonstration uses synthetic case records and runs offline.
"""
from dataclasses import dataclass
from time import perf_counter


@dataclass
class StageMetrics:
    stage: str
    attempts: int = 0
    elapsed_seconds: float = 0.0
    input_tokens: int = 0
    success: bool = False
    error: str = ""


class StageFailure(RuntimeError):
    def __init__(self, metrics):
        super().__init__(f"Required stage failed: {metrics[-1].stage}")
        self.metrics = metrics


def run_pipeline(document, workers, max_attempts=2):
    if max_attempts < 1:
        raise ValueError("max_attempts must be positive")
    evidence = {"document": document}
    metrics = []
    for name in ("extract", "research", "write"):
        stage = StageMetrics(name)
        metrics.append(stage)
        start = perf_counter()
        for attempt in range(1, max_attempts + 1):
            stage.attempts = attempt
            try:
                output, tokens = workers[name](evidence.copy())
            except (TimeoutError, ConnectionError) as error:
                stage.error = str(error)
                continue
            stage.input_tokens = tokens
            stage.success = True
            stage.error = ""
            evidence[name] = output
            break
        stage.elapsed_seconds = perf_counter() - start
        if not stage.success and name != "research":
            raise StageFailure(metrics)
    return evidence["write"], metrics


if __name__ == "__main__":
    workers = {
        "extract": lambda data: ([data["document"]], 0),
        "research": lambda data: ([], 0),
        "write": lambda data: ("Recorded fact: " + data["extract"][0], 0),
    }
    memo, metrics = run_pipeline("Delivery signed on 4 May.", workers)
    print(memo)
    print([(stage.stage, stage.attempts, stage.success) for stage in metrics])
