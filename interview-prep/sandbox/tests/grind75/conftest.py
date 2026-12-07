import os
import signal

import pytest


@pytest.fixture
def check_speed():
    """Time only the submitted code, excluding fixture construction and checking."""
    def run(function, *args):
        if not hasattr(signal, "setitimer"):
            pytest.skip("Performance checks require POSIX interval timers")

        seconds = float(os.environ.get("GRIND75_TIMEOUT", "2"))
        if seconds <= 0:
            raise ValueError("GRIND75_TIMEOUT must be positive")

        def expired(_signum, _frame):
            pytest.fail(f"Time limit exceeded ({seconds:g}s)")

        previous_handler = signal.signal(signal.SIGALRM, expired)
        try:
            signal.setitimer(signal.ITIMER_REAL, seconds)
            return function(*args)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous_handler)

    return run
