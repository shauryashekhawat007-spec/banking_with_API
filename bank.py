
import sqlite3
from bankaccount import BankAccount


class Bank:
    def __init__(self):
        self.conn = sqlite3.connect("bank.db",check_same_thread=False)
        self.create_table()

    def create_table(self):
         
        data = """
        CREATE TABLE IF NOT EXISTS accounts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            balance INTEGER)"""
        self.conn.execute(data)
        self.conn.commit()


    def create_account(self,name,balance):
        if balance < 0 :
            return "check your balance"
        data = """
        INSERT INTO accounts(name,balance) VALUES(?,?) """
        cursor = self.conn.cursor()
        cursor.execute(data,
            (name,balance))
        self.conn.commit()
        return {"message":"Account created"}


    def deposit(self,account_id,amount):
        if amount <= 0:
           return "invalid amount"
        
        data = """ UPDATE accounts SET balance = balance + ? WHERE id = ?"""
        cursor=self.conn.cursor()
        cursor.execute(data,
            (amount,account_id))
        self.conn.commit()
        return self.find_account(account_id)

       
    def withdraw(self, account_id, amount):
        check = self.find_account(account_id)
        if "error" in check:
            return check
        if amount <= 0:
            return {"error": "Invalid amount"}
        if amount > check["balance"]:
            return {"error": "Insufficient balance"}
        data = """UPDATE accounts SET balance = balance - ? WHERE id = ? """
        cursor = self.conn.cursor()
        cursor.execute(data, (amount, account_id))
        self.conn.commit()
        return self.find_account(account_id)
    

    def find_account(self,account_id):
        data = """
        SELECT * FROM accounts WHERE id = ? """
        cursor=self.conn.cursor()
        cursor.execute(data,(account_id,))
        row=cursor.fetchone()
        if row:
            account=BankAccount(
                row[0],
                row[1],
                row[2])
            return account.to_dict()
        return {"error":"Account not found"}

    def get_all_accounts(self):
        cursor=self.conn.cursor()
        cursor.execute("SELECT * FROM accounts")
        rows=cursor.fetchall()
        accounts=[]
        for row in rows:
            account=BankAccount(
                row[0],
                row[1],
                row[2])
            accounts.append(
                account.to_dict())
        return accounts