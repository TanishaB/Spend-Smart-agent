# agents/expense_logger.py
import pandas as pd

CSV_FILE = "expenses.csv"

class ExpenseLoggerAgent:
    def __init__(self):
        self.name = "ExpenseLogger"

    def execute(self, params):
        df = pd.read_csv(CSV_FILE)
        new_entry = pd.DataFrame([[params["date"], params["category"], params["type"], params["amount"], params.get("notes","")]],
                                 columns=["Date", "Category", "Type", "Amount", "Notes"])
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        return f"Added {params['amount']} under {params['category']} as {params['type']}."