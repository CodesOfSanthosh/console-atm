class ATM:
    def __init__(self):
        self.balance = 10000
        self.pin = "1234"
        self.history = []

    def authenticate(self):
        for attempt in range(3):
            entered_pin = input("Enter your 4-digit PIN: ")
            if entered_pin == self.pin:
                print("\nLogin Successful!\n")
                return True
            else:
                print("Incorrect PIN")
        print("\nToo many attempts. Card blocked.")
        return False

    def check_balance(self):
        print(f"\nCurrent Balance: ₹{self.balance}")
        self.history.append("Checked Balance")

    def deposit(self):
        amount = int(input("Enter amount to deposit: ₹"))
        if amount > 0:
            self.balance += amount
            self.history.append(f"Deposited ₹{amount}")
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid amount")

    def withdraw(self):
        amount = int(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            self.history.append(f"Withdrew ₹{amount}")
            print(f"₹{amount} withdrawn successfully.")

    def show_history(self):
        print("\nTransaction History:")
        if not self.history:
            print("No transactions yet.")
        else:
            for i, transaction in enumerate(self.history, start=1):
                print(f"{i}. {transaction}")

    def menu(self):
        while True:
            print("\n====== ATM MENU ======")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Exit")

            choice = input("Choose an option (1-5): ")

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                self.show_history()
            elif choice == "5":
                print("\nThank you for using ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


atm = ATM()
if atm.authenticate():
    atm.menu()
