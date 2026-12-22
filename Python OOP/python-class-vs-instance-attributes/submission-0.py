class BankAccount: 
    total_accounts = 0
    total_balance = 0
    
    def __init__(self, name, balance) -> None:
        self.name = name
        self.balance = balance
        BankAccount.total_accounts += 1
        BankAccount.total_balance += balance


# TODO: Create two accounts
alice_bankac = BankAccount("Alice", 1000)
bob_bankac = BankAccount("Bob", 2000)
# TODO: Print the information using the mentioned format
print(f"{alice_bankac.name}'s balance: ${alice_bankac.balance}")
print(f"{bob_bankac.name}'s balance: ${bob_bankac.balance}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")
