# Football Transfers Multi-Agent System (MAS)

A sophisticated multi-agent system built using the **Google Agent Development Kit (ADK)** to provide expert football tactical advice and scouting recommendations.

## Features
- **Intelligent Input Parsing**: Extracts budget, tactical needs, and opponents from natural language.
- **Opposition Analysis**: Researches specific opponent tactics and weaknesses.
- **Tactical Blueprinting**: Designs custom game plans based on the match context.
- **Global Scouting**: Recommends players based on tactical fit and financial constraints.
- **Financial Auditing**: Ensures all recommendations are within the specified budget.
- **Agent Orchestration**: Powered by Gemini LLMs for reasoning and summarization.

## Architecture
The system utilizes a specialized agent pipeline:
- `input_agent`: Orchestrates the initial query parsing.
- `opposition_agent`: Analyzes the enemy team.
- `tactics_agent`: Provides counter-tactics.
- `scouting_agent`: Filters player data for the best fit.
- `financial_agent`: Audits the shortlisted players.
- `recommendation_agent`: Final synthesis of the advice.

## Prerequisites
- Python 3.10+
- Google Gemini API Key

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd Football-Transfers-MAS-ADK
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure your environment:
   Create a `.env` file in the root directory and add your API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

## Running the System

### 1. Web Interface (Recommended)
Launch the interactive web-based dashboard:
```bash
adk web agents
```
Open your browser and navigate to the URL provided (default: `http://localhost:8000`).

### 2. CLI Mode (Direct Interaction)
You can also run the agent directly in your terminal:
```bash
adk run agents/football_advisor
```

## Sample Queries
- "Our academy needs a reset. Find three wonderkids (U-21) for the creative midfield role. Let's keep the total investment under €35M."
- "Prepare a defensive masterclass for our home game against Liverpool. They rely heavily on transitions; how do we nullify Salah's impact? Suggest two elite center-backs with a total budget of €80M."
- "I need a 'bargain' striker who is currently undervalued but has high expected goals (xG). Budget is €15M."

## 💡 Tips for Better Results
- **Be Specific**: Mentioning a specific **Opponent** (e.g., "Real Madrid") triggers the `opposition_agent` for deep tactical research.
- **Use Currency Symbols**: Include symbols like **€**, **$**, or **£**. The `financial_agent` uses these to audit and filter the scouting shortlist.
- **Age is Key**: Using terms like "U-21", "Wonderkid", "Academy", or "Future" prioritizes younger players in the scouting logic.
- **Define Strategy**: Mentioning a tactical style (e.g., "High Press", "Gegenpressing", "Low Block") helps the `tactics_agent` create more accurate blueprints.

## License

MIT
