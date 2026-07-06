class BankAccount:

    def __init__(self,id,name,balance):
        self.id = id
        self.name = name
        self.balance = balance


    def to_dict(self):
        return {
            "account_id": self.id,
            "name": self.name,
            "balance": self.balance
        }