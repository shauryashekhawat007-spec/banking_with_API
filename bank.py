
import json
from bankmanager import Bankaccount


class Bank:
    def __init__(self):
        self.accounts = []

        try:
            self.load_data_from_file()
        except FileNotFoundError:
            pass

    def save_to_file(self):
        data = []

        for account in self.accounts:
            data.append(account.to_dict())

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data_from_file(self):
        with open("data.json", "r") as file:
            data = json.load(file)
        for item in data:
            account = Bankaccount(
                item["account_holder"],
                item["balance"]
            )
            self.accounts.append(account)

    def create_account(self, account_holder, balance):
        account = self.find_accounts(account_holder)
        if account:
            return {
                "success": False,
                "message": "Account already exists"
            }
        account = Bankaccount(account_holder, balance)
        self.accounts.append(account)
        self.save_to_file()
        return {
            "success": True,
            "message": "Account created successfully",
            "account_holder": account_holder,
            "balance": balance
        }

    def deposit_money(self, account_holder, amount):
        
        account = self.find_accounts(account_holder)
        if account is None:
            return {
                "success": False,
                "message": "Account does not exist"
            }
        account.balance += amount
        self.save_to_file()
        return {
            "success": True,
            "message": "Amount deposited successfully",
            "account_holder": account_holder,
            "balance": account.balance
        }

    def withdraw_money(self, account_holder, amount):
        account = self.find_accounts(account_holder)
        if not account:
            return {
                "success": False,
                "message": "Account does not exist"
            }
        account.withdraw(amount)
        self.save_to_file()
        return {
            "success": True,
            "message": "Amount withdrawn successfully",
            "account_holder": account_holder,
            "balance": account.balance
        }


    def check_balance(self, account_holder):
        account = self.find_accounts(account_holder)
        if not account:
            return {
                "success": False,
                "message": "Account does not exist"
            }
        return {
            "success": True,
            "account_holder": account_holder,
            "balance": account.balance
        }


    def delete_accounts(self, account_holder):
        account = self.find_accounts(account_holder)
        if not account:
            return {
                "success": False,
                "message": "Account does not exist"
            }
        self.accounts.remove(account)
        self.save_to_file()
        return {
            "success": True,
            "message": "Account deleted successfully"
        }


    def find_accounts(self, account_holder):
        for account in self.accounts:
            if account.account_holder == account_holder:
                return account
        return None
    
    def view_all_accounts(self):
        if len(self.accounts) == 0:
            return {
                "success": False,
                "message": "No accounts available"
            }
        accounts = []
        for account in self.accounts:
            accounts.append({
                "account_holder": account.account_holder,
                "balance": account.balance
            })
        return {
            "success": True,
            "message": "Our bank account holders list",
            "accounts": accounts
        }