import os
from utils.data_loader import load_json

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def get_transactions():
    return load_json(
        os.path.join(BASE_DIR, "data", "transactions.json")
    )