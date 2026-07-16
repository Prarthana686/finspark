import os

from utils.data_loader import load_json

BASE_DIR = os.path.dirname(os.path.dirname(__file__))


def correlate():

    logs = load_json(
        os.path.join(BASE_DIR, "data", "cyber_logs.json")
    )

    transactions = load_json(
        os.path.join(BASE_DIR, "data", "transactions.json")
    )

    correlated_data = []

    for log in logs:

        for transaction in transactions:

            if log["user_id"] == transaction["user_id"]:

                correlated_data.append({

                    "user": log["username"],

                    "location": log["location"],

                    "device": log["device"],

                    "vpn": log["vpn"],

                    "password_changed": log["password_changed"],

                    "amount": transaction["amount"],

                    "merchant": transaction["merchant"],

                    "new_beneficiary": transaction["new_beneficiary"]

                })

    return correlated_data