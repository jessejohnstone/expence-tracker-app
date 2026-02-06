import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Prefer an existing root-level file (typo in original project: "expences.text").
# If that file exists, use it. Otherwise ensure a `data/` directory and use
# `data/expenses.txt` as the storage file.
root_legacy = os.path.join(BASE_DIR, "expences.text")
data_dir = os.path.join(BASE_DIR, "data")

if os.path.exists(root_legacy):
    DATA_FILE = root_legacy
else:
    if not os.path.exists(data_dir):
        os.makedirs(data_dir, exist_ok=True)
    DATA_FILE = os.path.join(data_dir, "expenses.txt")


def initialize():
    if not os.path.exists(DATA_FILE):
        open(DATA_FILE, "w").close()


def add_expense(amount, category, desc):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(DATA_FILE, "a") as file:
        file.write(f"{date}|{amount}|{category}|{desc}\n")


def get_expenses():
    expenses = []
    total = 0

    with open(DATA_FILE, "r") as file:
        for line in file:
            if line.strip():
                date, amount, cat, desc = line.strip().split("|")

                amount = float(amount)

                expenses.append(
                    (date, amount, cat, desc)
                )

                total += amount

    return expenses, total


def get_summary():
    summary = {}

    with open(DATA_FILE, "r") as file:
        for line in file:
            if line.strip():
                _, amount, cat, _ = line.strip().split("|")

                amount = float(amount)

                if cat in summary:
                    summary[cat] += amount
                else:
                    summary[cat] = amount

    return summary
