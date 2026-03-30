import os
import sys

# Add the parent directories to sys.path so we can import from the existing logic
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from google.adk.apps.app import App
from google.adk.agents.llm_agent import LlmAgent
from core.root_agent import run_agent

def get_football_advice(user_input: str) -> str:
    """Gets football tactic and transfer recommendations. use this when user asks for football advice."""
    return run_agent(user_input)

agent = LlmAgent(
    name="football_advisor",
    model="gemini-2.5-flash",
    instruction="You are a football tactician and scout. Use the get_football_advice tool, and then summarize the answer nicely for the user.",
    tools=[get_football_advice],
)

app = App(
    name="football_advisor",
    root_agent=agent
)
