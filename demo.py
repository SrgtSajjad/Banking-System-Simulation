from semaphore import *
from mutex import *
from banking import *
from threads import *

def main():
    print("=== Banking System Demo ===")
    bank = BankingSystem(num_accounts=10, initial_balance=1000)
    print(f"Initial total money: ${bank.get_total_money()}")

    atm_threads = [ATMThread(i, bank, num_operations=200) for i in range(3)]
    for t in atm_threads:
        t.start()

    for t in atm_threads:
        t.join()

    print("Demo complete!")
    print(f"Final total money: ${bank.get_total_money()}")


if __name__ == "__main__":
    main()
