from mcp.server.fastmcp import FastMCP
from agents.expense_logger import ExpenseLoggerAgent
from agents.summary_agent import SummaryAgent
from agents.suggestion_agent import SuggestionAgent
mcp = FastMCP("spendsmart")

@mcp.tool()
def log_expense(params):
    agent = ExpenseLoggerAgent()
    return agent.execute(params)

@mcp.tool()
def summarize_expenses(params):
    # Placeholder for summary logic
    agent = SummaryAgent()
    return agent.execute(params)


@mcp.tool()
def suggestion_engine(params):
    # Placeholder for suggestion logic
    agent = SuggestionAgent()
    return agent.execute(params)

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()