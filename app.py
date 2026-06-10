# from flask import Flask, jsonify, request
# from bank import Bank 
# app = Flask(__name__)
# bank = Bank()

# @app.route('/')
# def demo():
#     return "Server is running"

# @app.route('/create_account', methods=['POST'])
# def create_account():
#     data = request.get_json()
#     name = data.get('name')
#     balance = data.get('balance')
#     result = bank.create_account(name, balance)
#     return jsonify(result)


# @app.route('/deposit', methods=['POST'])
# def deposit_money():
#     data = request.get_json()
#     account = data.get('account')
#     amount = data.get('amount')
#     result = bank.deposit_money(account, amount)
#     return jsonify(result)


# @app.route('/withdraw', methods=['POST'])
# def withdraw():
#     data = request.get_json()
#     account = data.get('account')
#     amount = data.get('amount')    
#     result = bank.withdraw_money(account, amount)
#     return jsonify(result)


# @app.route('/balance/<account>', methods=['GET'])
# def get_balance(account):
#     result = bank.check_balance(account)
#     return jsonify(result)

# if __name__ == '__main__':
# app.run(debug=True)

from flask import Flask, jsonify, request
from bank import Bank

app = Flask(__name__)

bank = Bank()


@app.route('/')
def home():
    return "Server is running"


@app.route('/create_account', methods=['POST'])
def create_account():
    data = request.get_json()

    name = data.get('name')
    balance = data.get('balance')

    result = bank.create_account(name, balance)

    return jsonify(result)


@app.route('/deposit', methods=['POST'])
def deposit():
    data = request.get_json()

    account = data.get('account')
    amount = data.get('amount')

    result = bank.deposit_money(account, amount)

    return jsonify(result)


@app.route('/withdraw', methods=['POST'])
def withdraw():
    data = request.get_json()

    account = data.get('account')
    amount = data.get('amount')

    result = bank.withdraw_money(account, amount)

    return jsonify(result)


@app.route('/balance/<account>', methods=['GET'])
def get_balance(account):
    result = bank.check_balance(account)

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)

    