from mutex import *


class InsufficientFundsError(Exception):
    pass


class BankAccount:
    def __init__(self, account_id, initial_balance=1000):
        self.account_id = account_id
        self.balance = initial_balance
        # use ReentrantMutex for per-account protection
        self._mutex = ReentrantMutex()

    # helper methods for locking externally if needed
    def lock(self):
        self._mutex.acquire()

    def unlock(self):
        self._mutex.release()

    def owned_by_current_thread(self):
        return self._mutex.owned_by_current_thread()


class BankingSystem:
    def __init__(self, num_accounts=10, initial_balance=1000):
        self.accounts = {}
        for i in range(num_accounts):
            self.accounts[i] = BankAccount(i, initial_balance=initial_balance)

    def deposit(self, account_id, amount):
        acct = self.accounts[account_id]
        acct.lock()
        try:
            acct.balance += amount
            return acct.balance
        finally:
            acct.unlock()

    def withdraw(self, account_id, amount):
        acct = self.accounts[account_id]
        acct.lock()
        try:
            if acct.balance < amount:
                raise InsufficientFundsError(
                    f"Account {account_id} has insufficient funds"
                )
            acct.balance -= amount
            return acct.balance
        finally:
            acct.unlock()

    def get_balance(self, account_id):
        acct = self.accounts[account_id]
        acct.lock()
        try:
            return acct.balance
        finally:
            acct.unlock()

    def get_total_money(self):
        # To avoid deadlocks we acquire locks in ascending account_id order
        accounts_sorted = sorted(self.accounts.items(), key=lambda kv: kv[0])
        # Acquire all locks
        for _, acct in accounts_sorted:
            acct.lock()
        try:
            total = sum(acct.balance for _, acct in accounts_sorted)
            return total
        finally:
            # Release all locks
            for _, acct in reversed(accounts_sorted):
                acct.unlock()
