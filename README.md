
# SpendSmart

Simple personal expense tracker agents for logging, summarizing, suggesting, and visualizing expenses.

## Installation

1. Activate your virtual environment:

	```powershell
	.venv\Scripts\Activate.ps1
	```

2. Install dependencies (project uses `pyproject.toml`):

	```powershell
	pip install -e .
	# or use your preferred tool (uv, pip, poetry) to sync dependencies
	```
3. In claude config add the below settings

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


## Usage Prompts

Get me summmary of the last quarter expenses
How much did i spend on trip in 2025
How much is the savings in 2025
Add my january 2026 salary as 30000, I spent 1500 on food and usual savings as 2025
Suggest me on my 2025 spending