# Thread Synchronization and Banking System Report

**Author:** Mohammd Sajjad Zanganeh
--- 

## 1. Implementation Challenges

### Reentrant Mutex Behavior

The difficulty was correctly handling **ownership tracking** and **reentrancy**:

* Each mutex needed to know **which thread currently owns it**.
* If the same thread calls `acquire()` again, it should **not block itself** — it should just increase an internal counter.
* When the thread calls `release()`, the counter should decrease and only fully unlock when the count reaches zero.

At first, I forgot to call `self._cond.notify()` after releasing the last lock.
This caused **waiting threads to never wake up**, which looked like a deadlock even though the logic was correct.
Adding `notify()` fixed it, allowing other threads to proceed.

---

### Preventing Deadlocks in `get_total_money()`

When calculating the total balance across all accounts, each account’s mutex needed to be locked before reading its balance.
However, if multiple threads tried to audit simultaneously, they could lock different accounts in **different orders** and **deadlock** each other.

Example:

* Thread A locks Account 0, then waits on Account 1.
* Thread B locks Account 1, then waits on Account 0.
  → Neither can continue.

The fix was to **always lock accounts in ascending ID order** and release in reverse order.
This ensures a consistent global lock order and completely eliminates circular wait conditions.

---

### Banking Race Conditions

During early testing, concurrent deposits caused incorrect balances because updates like

```python
acct.balance += amount
```

are **not atomic** in Python.
Two threads could read, modify, and write the balance at the same time.

The fix was to **wrap every balance modification with a `ReentrantMutex`**, ensuring that only one thread can modify an account’s balance at a time.

---

## 2. Synchronization Strategy

### Per-Account Locking

Each `BankAccount` has its own **`ReentrantMutex`** to protect its `balance`.
This fine-grained locking allows multiple threads to access different accounts simultaneously without interfering.

---

### Why Mutex over Semaphore

Semaphores allow multiple threads to enter a critical section up to a limit,
but a banking operation (like updating one account) must be **exclusive** — only one thread can modify a given account at a time.

---

### Lock Order Rule

All locks in the system follow this rule:

> Acquire in ascending account ID order, release in descending order.

This guarantees **no circular wait**, which prevents deadlocks during total balance audits.

---

## 3. Testing Results

### Overview

| Test                            | Purpose                                                | Result   |
| ------------------------------- | ------------------------------------------------------ | -------- |
| `test_semaphore_basic()`        | Verify semaphore limits concurrency                    | ✅ Passed |
| `test_mutex_ownership()`        | Check reentrant behavior and ownership tracking        | ✅ Passed |
| `test_concurrent_deposits()`    | Ensure no lost updates under parallel deposits         | ✅ Passed |
| `test_concurrent_withdrawals()` | Ensure no negative balances                            | ✅ Passed |
| `test_system_integrity()`       | Confirm total money remains constant under concurrency | ✅ Passed |

---

### Performance Observations

* With 3 ATM threads performing 200 operations each, the system remained stable and consistent.
* Lock contention increased slightly as the number of threads grew, which is expected behavior for fine-grained locks.

---

## 4. Conclusions

This project demonstrated how fundamental synchronization primitives can be implemented **from scratch** and applied to a realistic multi-threaded scenario.

Key takeaways:

* Even simple arithmetic (`balance += amount`) is **not atomic** in multithreaded environments.
* Consistent **lock acquisition order** is the key to preventing deadlocks.
* Proper synchronization ensures deterministic, repeatable results even with concurrent operations.

The final system correctly maintains data consistency under heavy concurrency, passing all tests and adhering to OS synchronization principles.

---

## References

* Python `threading` module documentation
* Classic OS literature on synchronization primitives (Silberschatz, Galvin & Gagne – *Operating System Concepts*)
* Lecture slides on mutual exclusion and deadlocks

