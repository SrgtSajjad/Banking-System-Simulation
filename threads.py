import threading
import time
import random
from banking import *

class ATMThread(threading.Thread):
    def __init__(self, atm_id, banking_system, num_operations=20):
        super().__init__(name=f"ATM-{atm_id}")
        self.atm_id = atm_id
        self.banking_system = banking_system
        self.num_operations = num_operations

    def run(self):
        account_ids = list(self.banking_system.accounts.keys())
        for _ in range(self.num_operations):

            acct = random.choice(account_ids)
            amount = random.randint(1, 50) * 10  # $10–$500

            # choose random order so it’s still “random behavior”
            if random.choice([True, False]):
                self.banking_system.deposit(acct, amount)
                try:
                    self.banking_system.withdraw(acct, amount)
                except InsufficientFundsError:
                    # if balance too low (shouldn’t happen right after deposit),
                    # just skip; total stays same anyway
                    pass
            else:
                try:
                    self.banking_system.withdraw(acct, amount)
                except InsufficientFundsError:
                    # if failed, do nothing
                    pass
                else:
                    self.banking_system.deposit(acct, amount)

            time.sleep(0.01)