

from bankmanager import Bankaccount
import json 
class Bank:
    def __init__(self):
        self.accounts = []
        

    def save_to_file(self):
        data = []
        for account in self.accounts:
            account_data = account.to_dict()
            data.append(account_data)
        with open("data.json", "w")as file:
            json.dump(data, file)


    def load_data_from_file(self):
        with open("data.json", "r")as file:
            data = json.load(file)
        for item in data:
            account = Bankaccount(
                item["account_holder"],
                item["balance"]
            )
            self.accounts.append(account)



    def create_account(self, account_holder, balance):

        account = self.find_accounts(account_holder)
        if account : 
            print("account already exist")
        else:
            account = Bankaccount(account_holder,balance)
            self.accounts.append(account)
            self.save_to_file()
            print("account created sucessfully")


    def deposit_money(self, account_holder, amount):
        account = self.find_accounts(account_holder)
        if account :
            account.deposit(amount)
            self.save_to_file()
            print("ammount deposited sucesfully")
        else:
            print("account not exist")


    def withdraw_money(self, account_holder, amount):
        account = self.find_accounts(account_holder)
        if account:
            account.withdraw(amount)
            self.save_to_file()
            print("ammount withdraw sucessfully")
        else:
            print("account not exist")

       

    def check_balance(self, account_holder):
        account = self.find_accounts(account_holder)
        if account:
            account.display_details()
            print("your account balance")
        else:
            print("account not exist")
       
    def view_all_accounts(self):
        
        if len(self.accounts) == 0:
            print("No accounts available")
        else:
            for i in self.accounts:
                i.display_details()
                print("BANK ACCOUNT HOLDERS LIST")
    
    def delete_accounts(self, account_holder):
        account = self.find_accounts(account_holder)
        if account:
            self.accounts.remove(account)
            self.save_to_file()
            print("Delated sucessfullly")
        else:
            print("username not match")
        
 
    def find_accounts(self,account_holders):
        for account in self.accounts:
            if account.account_holder == account_holders:
                return account
        return None

