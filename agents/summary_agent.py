# agents/summary_agent.py
import pandas as pd

CSV_FILE = "expenses.csv"

class SummaryAgent:
    def __init__(self):
        self.name = "SummaryAgent"

    def execute(self, params):
        period = params.get("period", "ME")
        df = pd.read_csv(CSV_FILE, parse_dates=["Date"])
        grouped = df.groupby([pd.Grouper(key="Date", freq=period), "Type"]).sum()["Amount"].unstack().fillna(0)
        return grouped.to_dict()