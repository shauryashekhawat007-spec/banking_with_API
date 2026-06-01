
from bank import Bank
account = Bank()

while True:

    print("\n1 Create Account")
    print("2 Deposit Money")
    print("3 Withdraw Money")
    print("4 Check Balance")
    print("5 View All Accounts")
    print("6 delete account")
    print("7 Exit")

    result = input("ENTER YOUR NUMBER HERE: ")

    if result == "1":

        account_holder = input("PLEASE ENTER YOUR NAME: ")
        balance = int(input("ENTER INITIAL BALANCE: "))
        account.create_account(account_holder, balance)

    elif result == "2":
        account_holder = input("ENTER ACCOUNT HOLDER NAME: ")
        amount = int(input("ENTER DEPOSIT AMOUNT: "))
        account.deposit_money(account_holder, amount)

    elif result == "3":
        account_holder = input("ENTER ACCOUNT HOLDER NAME: ")
        amount = int(input("ENTER WITHDRAW AMOUNT: "))
        account.withdraw_money(account_holder, amount)

    elif result == "4":
        account_holder = input("ENTER ACCOUNT HOLDER NAME: ")
        account.check_balance(account_holder) 

    elif result == "5":
        account.view_all_accounts()

    elif result == "6":
        account_holder = input("ENTER ACCOUNT HOLDER NAME WANT TO DETETE: ")
        account.delete_accounts(account_holder)

    elif result == "7":
        print("EXIT")   
        break

    else:
        print("PLEASE ENTER CORRECT NUMBER")
