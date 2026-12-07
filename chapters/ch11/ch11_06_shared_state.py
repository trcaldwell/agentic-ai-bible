"""Section 11.7. A versioned handoff between workers in one process."""
from copy import deepcopy
from threading import Lock


class SharedState:
    def __init__(self):
        self._lock = Lock()
        self._version = 0
        self._data = {}

    def snapshot(self):
        with self._lock:
            return self._version, deepcopy(self._data)

    def publish(self, version, changes):
        with self._lock:
            if version != self._version:
                raise ValueError("Stale snapshot; read the latest state before retrying")
            self._data.update(deepcopy(changes))
            self._version += 1
            return self._version


if __name__ == "__main__":
    state = SharedState()
    version, _ = state.snapshot()
    state.publish(version, {"facts": ["Delivery receipt signed"]})
    print(state.snapshot())
