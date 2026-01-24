import threading

class ReentrantMutex:
    def __init__(self):
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)
        self._owner = None  # thread id of owner
        self._count = 0     # reentrant count

    def acquire(self):
        """Lock the mutex. If already locked by current thread, increment count (reentrant)."""
        ident = threading.get_ident()
        with self._lock:
            if self._owner == ident:
                # reentrant acquire
                self._count += 1
                return
            # wait until unlocked
            while self._owner is not None:
                self._cond.wait()
            # take ownership
            self._owner = ident
            self._count = 1

    def release(self):
        """
        Release the mutex. Raise RuntimeError if called by non-owner thread.
        """
        ident = threading.get_ident()
        with self._lock:
            if self._owner != ident:
                raise RuntimeError("Mutex release attempted by non-owner thread")
            self._count -= 1
            if self._count == 0:
                self._owner = None
                # wake one waiter
                self._cond.notify()

    def is_locked(self):
        with self._lock:
            return self._owner is not None

    def owned_by_current_thread(self):
        with self._lock:
            return self._owner == threading.get_ident()
