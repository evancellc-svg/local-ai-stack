"""One-seat gate: interactive priority, expired waiters fail fast.

A single local model seat serves all callers. Background batch must never
starve an interactive request, and abandoned calls must not hold the seat.
"""
import threading, time

class SeatGate:
    def __init__(self):
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)
        self._busy = False
        self._interactive_waiting = 0

    def acquire(self, interactive=True, budget_s=90):
        deadline = time.monotonic() + budget_s
        with self._cond:
            if interactive:
                self._interactive_waiting += 1
            try:
                while self._busy or (not interactive and self._interactive_waiting):
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        return False  # fail fast to fallback, do not zombie
                    self._cond.wait(timeout=remaining)
                self._busy = True
                return True
            finally:
                if interactive:
                    self._interactive_waiting -= 1

    def release(self):
        with self._cond:
            self._busy = False
            self._cond.notify_all()

if __name__ == "__main__":
    gate = SeatGate()
    assert gate.acquire(interactive=True, budget_s=1)
    assert not gate.acquire(interactive=False, budget_s=0.2)  # batch waits/fails
    gate.release()
    assert gate.acquire(interactive=False, budget_s=1)
    gate.release()
    print("seat gate ok")
