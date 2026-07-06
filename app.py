
from flask import Flask,request,jsonify
from bank import Bank
app = Flask(__name__)
bank = Bank()

@app.route("/create",methods=["POST"])
def create_account():
    data=request.json
    result=bank.create_account(
        data["name"],
        data["balance"]
    )
    return jsonify(result)


@app.route("/deposit",methods=["POST"])
def deposit():
    data=request.json
    result=bank.deposit(
        data["account_id"],
        data["balance"]
    )
    return jsonify(result)


@app.route("/withdraw",methods =["POST"])
def withdraw():
    data=request.json
    result=bank.withdraw(
        data["account_id"],
        data["balance"]
    )
    return jsonify(result)

@app.route("/balance", methods =["GET"])
def balance():
    account_id = request.args.get("account_id")
    result = bank.find_account(
        int(account_id)
    )
    return jsonify(result)

@app.route("/accounts",methods =["GET"])
def accounts():
    return jsonify(
        bank.get_all_accounts()
    )
app.run(debug=True)