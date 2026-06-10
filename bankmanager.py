# import json
# class Bankaccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder = account_holder
#         self.balance = balance

#     def to_dict(self):

#         return {
#             "account_holder": self.account_holder,
#             "balance": self.balance
#     }

#     def deposit(self, amount):
#         if amount <= 0:
#             print("wrong deposit amount")
#         else:
#             self.balance = self.balance + amount
#             print("Money deposited successfully: ",amount)

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("invaild amount")  

#         elif amount > self.balance:
#             print("insufficiat balance")

#         else:
#             self.balance = self.balance - amount
#             print("ammount withdarw sucessfully")
#             print(self.display_details())
   
#     def display_details(self):
#         print("Account Holder:", self.account_holder)
#         print("Balance:", self.balance)
class Bankaccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def to_dict(self):
        return {
            "account_holder": self.account_holder,
            "balance": self.balance
        }