
# SpendSmart

Simple personal expense tracker composed of small agents for logging, summarizing, suggesting, and visualizing expenses.

## Installation

1. Activate your virtual environment:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. Install project dependencies (uses `pyproject.toml`):

   ```powershell
   pip install -e .
   # or use your preferred tool (uv, pip, poetry) to sync dependencies
   ```

3. (Optional) Add an MCP server entry to your Claude-like config so the UI can run this project:

   ```json
   {
     "mcpServers": {
       "spend_smart": {
         "command": "uv",
         "args": [
           "--directory",
           "your_project_directory",
           "run",
           "main.py"
         ]
       }
     }
   }
   ```

## Usage

The repository contains small agent classes under `agents/`:

- `ExpenseLoggerAgent` — append a row to `expenses.csv`.
- `SummaryAgent` — return aggregated spend by period and type.
- `SuggestionAgent` — recommend categories to reduce spending.
- `VisualizationAgent` — (TBD) produce charts from `expenses.csv`.

Quick examples (Python):

```python
from agents.expense_logger import ExpenseLoggerAgent
from agents.summary_agent import SummaryAgent

# Log an expense
ExpenseLoggerAgent().execute({
    "date": "2026-02-01",
    "category": "Groceries",
    "type": "Debit",
    "amount": 45.20,
    "notes": "Weekly groceries"
})

# Get quarterly summary
print(SummaryAgent().execute({"period": "Q"}))
```

## Example natural-language prompts

Use these prompts in a Claude-like UI; the JSON shows the structured input the agents expect.

- Log an expense

  Prompt: "Log an expense on 2026-02-01 for Groceries, debit, $45.20 — weekly groceries."

  JSON:

  ```json
  {
    "date": "2026-02-01",
    "category": "Groceries",
    "type": "Debit",
    "amount": 45.20,
    "notes": "Weekly groceries"
  }
  ```

- Quarterly summary

  Prompt: "Get me a summary of the last quarter's expenses."

  JSON:

  ```json
  { "period": "Q" }
  ```

- Monthly suggestion

  Prompt: "Which categories should I cut back on this month?"

  JSON:

  ```json
  { "period": "M" }
  ```

## Notes

- Ensure `expenses.csv` exists and has header: `Date,Category,Type,Amount,Notes`.
- Period codes follow pandas offset aliases (e.g., `D`, `W`, `M`, `Q`).
