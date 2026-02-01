# agents/suggestion_agent.py
import pandas as pd

CSV_FILE = "expenses.csv"

class SuggestionAgent:
    def __init__(self):
        self.name = "SuggestionAgent"


    def execute(self, params):
        period = params.get("period", "ME")
        df = pd.read_csv(CSV_FILE, parse_dates=["Date"])
        grouped = df.groupby([pd.Grouper(key="Date", freq=period), "Category"]).sum()["Amount"]
        top_categories = grouped.sort_values(ascending=False).head(3)
        return {
            "top": top_categories.to_dict(),
            "suggestion": f"Reduce spending in {top_categories.index[0][1]}"
        }