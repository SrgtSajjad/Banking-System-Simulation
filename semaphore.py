import threading
import time

class CountingSemaphore:
    def __init__(self, initial_value=1):
        if initial_value < 0:
            raise ValueError("initial_value must be >= 0")
        self._value = initial_value
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)

    def acquire(self, timeout=None):
        """
        Decrease semaphore value by 1.
        Block if value would become negative.
        Return True if acquired, False if timeout.
        """
        end = None
        if timeout is not None:
            end = time.time() + timeout

        with self._lock:
            while self._value <= 0:
                if timeout is None:
                    self._cond.wait() # release lock and wait indefinitely
                else:
                    remaining = end - time.time()
                    if remaining <= 0:
                        return False
                    self._cond.wait(timeout=remaining) # release lock and wait with timeout
                    # loop to re-check condition or eventual timeout
            self._value -= 1
            return True

    def release(self):
        """Increase semaphore value by 1 and wake waiting thread if any"""
        with self._lock:
            self._value += 1
            # notify one waiting thread 
            self._cond.notify()

    def get_value(self):
        """Return current semaphore value (for debugging)"""
        with self._lock:
            return self._value