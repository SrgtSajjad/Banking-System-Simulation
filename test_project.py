from semaphore import *
from mutex import *
from banking import *
from threads import *


def test_semaphore_basic():
    sem = CountingSemaphore(initial_value=2)
    active = 0
    active_lock = threading.Lock()
    acquired_counts = []  # stores aquire logs

    def worker(i):
        nonlocal active  # use the active variable outsie this function
        got = sem.acquire()
        if not got:
            acquired_counts.append(False)
            return
        with active_lock:
            active += 1
            # record active; should never exceed 2
            acquired_counts.append(active)
        time.sleep(0.1)  # do something
        with active_lock:
            active -= 1
        sem.release()

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # check none of recorded active > 2
    assert all(
        x is False or x <= 2 for x in acquired_counts
    ), "Semaphore allowed >2 concurrent"


def test_mutex_ownership():
    mu = ReentrantMutex()
    result = []

    def owner_thread():
        mu.acquire()
        try:
            mu.acquire()  # reentrant
            result.append("reentrant_acquired")
            mu.release()
            mu.release()
        except Exception as e:
            result.append(f"owner_error:{e}")

    def other_thread():
        try:
            mu.release()  # should raise an exception
            result.append("other_released_ok")
        except RuntimeError:
            result.append("other_release_failed")

    t1 = threading.Thread(target=owner_thread)
    t1.start()
    t1.join()

    t2 = threading.Thread(target=other_thread)
    t2.start()
    t2.join()

    assert "reentrant_acquired" in result
    assert "other_release_failed" in result


def test_concurrent_deposits():
    bank = BankingSystem(num_accounts=1, initial_balance=1000)
    num_threads = 10
    amount = 100

    def depositor():
        bank.deposit(0, amount)

    threads = [threading.Thread(target=depositor) for _ in range(num_threads)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    final = bank.get_balance(0)
    expected = 1000 + num_threads * amount  # 1000 + 10*100 = 2000
    assert final == expected, f"Expected {expected}, got {final}"


def test_concurrent_withdrawals():
    bank = BankingSystem(num_accounts=1, initial_balance=1000)

    def withdrawer():
        try:
            bank.withdraw(0, 200)
        except InsufficientFundsError:
            pass

    threads = [threading.Thread(target=withdrawer) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    bal = bank.get_balance(0)
    assert bal >= 0, "Negative balance occurred"


def test_system_integrity():
    bank = BankingSystem(num_accounts=10, initial_balance=1000)
    initial_total = bank.get_total_money()
    atm_threads = [ATMThread(i, bank, num_operations=100) for i in range(3)]

    # start
    for t in atm_threads:
        t.start()

    for t in atm_threads:
        t.join()

    final_total = bank.get_total_money()
    assert (
        final_total == initial_total
    ), f"Total mismatch: {initial_total} != {final_total}"


def run_all_tests():
    print("Running test_semaphore_basic()")
    test_semaphore_basic()
    print("OK")

    print("Running test_mutex_ownership()")
    test_mutex_ownership()
    print("OK")

    print("Running test_concurrent_deposits()")
    test_concurrent_deposits()
    print("OK")

    print("Running test_concurrent_withdrawals()")
    test_concurrent_withdrawals()
    print("OK")

    print("Running test_system_integrity()")
    test_system_integrity()
    print("OK")


if __name__ == "__main__":
    run_all_tests()
    print("All tests passed.")
