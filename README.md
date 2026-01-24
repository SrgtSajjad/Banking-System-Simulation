# 🏦 Thread-Safe Banking System Simulation

**Author:** Mohammad Sajjad Zanganeh

A **multi-threaded banking system simulation** demonstrating **custom-built synchronization primitives** in Python.
Supports **safe concurrent deposits and withdrawals** while preventing **race conditions** and **deadlocks**.

---

## 🚀 Features

* ✅ Custom **Counting Semaphore**
* ✅ Custom **Reentrant Mutex** with ownership tracking and reentrancy
* ✅ Thread-safe **Banking System**
* ✅ Deadlock prevention via **consistent lock ordering**
* ✅ Comprehensive **unit tests** ensuring correctness
* ✅ Clean, modular Python code

---

## 📂 Project Structure

```
banking_project/
├── semaphore.py       # CountingSemaphore implementation
├── mutex.py           # ReentrantMutex implementation
├── banking.py         # BankAccount and BankingSystem classes
├── threads.py         # ATMThread class
├── test_project.py    # Full test suite
├── demo.py            # Demonstration script
├── README.md          # This file
└── report.md          # Detailed project report
```

---

## ⚡ Quick Start

### 1️⃣ Run the Demo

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

### 2️⃣ Run the Tests

```bash
python3 test_project.py
```

**Expected Output:**

```
All tests passed.
```

---

## 🧩 Key Components

| Component           | Purpose                                                  |
| ------------------- | -------------------------------------------------------- |
| `CountingSemaphore` | Limits access to shared resources concurrently           |
| `ReentrantMutex`    | Allows the same thread to re-acquire a lock safely       |
| `BankingSystem`     | Provides thread-safe deposit/withdrawal operations       |
| `ATMThread`         | Simulates multiple ATMs performing concurrent operations |

---

## 🔑 Implementation Highlights

* **Per-account locking:** Each bank account has its own `ReentrantMutex` for fine-grained concurrency.
* **Lock order rule:** Acquire locks in ascending account ID order and release in descending order to **prevent deadlocks**.
* **Atomic balance updates:** Every `balance` modification is protected with a mutex to avoid race conditions.
* **Deadlock-free auditing:** Total balance calculations lock accounts consistently to avoid circular waits.

---

## 💡 Concepts Demonstrated

* Thread synchronization and critical sections
* Custom semaphore and reentrant mutex implementation
* Deadlock prevention strategies
* Safe concurrent resource management
* Race condition identification and resolution
