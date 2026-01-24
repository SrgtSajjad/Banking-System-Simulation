# Thread Synchronization and Banking System Report

**Author:** Mohammd Sajjad Zanganeh
--- 

### Language & Requirements

* Python **3.8+**
* No external libraries needed (only the built-in `threading` and `time` modules)

---

## Overview

This project demonstrates **multi-threaded synchronization** using custom-built primitives:

* A **Counting Semaphore**
* A **Reentrant Mutex**

These primitives are used to implement a **thread-safe banking system** that supports concurrent deposits and withdrawals without race conditions.

---

## Project Structure

```
banking_project/
├── semaphore.py         # CountingSemaphore implementation
├── mutex.py             # ReentrantMutex implementation
├── banking.py           # BankAccount and BankingSystem classes
├── threads.py           # ATMThread class (no auditor)
├── test_project.py      # All test cases
├── demo.py              # Demonstration script
├── README.md            # Setup and usage instructions
└── report.md            # Project analysis and explanations
```

---

## How to Run

### 1. Clone or copy the project

Put all files inside a folder named `banking_project/`.

### 2. Run the demo

The demo runs a small simulation with multiple ATM threads operating on the same bank.

```bash
cd banking_project
python3 demo.py
```

**Expected Output:**

```
=== Banking System Demo ===
Initial total money: $10000
Demo complete!
Final total money: $10000
```

The exact order of ATM operations may vary since they run concurrently.

---

### 3. Run the tests

To verify your synchronization primitives and banking system:

```bash
python3 test_project.py
```

**Expected Output:**

```
Running test_semaphore_basic()
OK
Running test_mutex_ownership()
OK
Running test_concurrent_deposits()
OK
Running test_concurrent_withdrawals()
OK
Running test_system_integrity()
OK
All tests passed.
```

---

## Key Components

### CountingSemaphore (`semaphore.py`)

Implements a classic counting semaphore using only:

* `threading.Lock`
* `threading.Condition`

Used to control access to a limited number of resources.

---

### ReentrantMutex (`mutex.py`)

Custom reentrant mutual exclusion lock with:

* Ownership tracking (`_owner`)
* Reentrancy count (`_count`)
* Support for safe waiting (`Condition.wait()` / `notify()`)

---

### BankingSystem (`banking.py`)

Implements a simple multi-threaded bank with:

* Thread-safe deposits and withdrawals
* Per-account locks
* Consistent total money tracking (no race conditions)

---

### ATMThread (`threads.py`)

Simulates ATM machines performing random deposits and withdrawals on shared accounts.

Each ATM runs in its own thread and uses the `BankingSystem` API safely via custom locks.

---

## Features

* Custom-built synchronization primitives
* Thread-safe concurrent banking operations
* Deadlock-free locking strategy
* Full test suite verifying correctness
* Clean, modular Python code

---

## Notes

* The **AuditorThread** (optional from original design) was intentionally removed to simplify the system and focus on synchronization correctness.
* All synchronization is implemented **from scratch**, with no use of Python’s built-in `Semaphore` or `RLock`.

---

## Concepts Demonstrated

* Thread synchronization
* Critical sections
* Reentrancy
* Deadlock prevention via lock ordering
* Race condition debugging
* Safe concurrent resource management

