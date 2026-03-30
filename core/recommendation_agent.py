from config import model

def generate_recommendation(audited_players: str, data: dict) -> str:
    prompt = f"""
    You are a football director.
    
    The CFO has audited the scouting list:
    {audited_players}
    
    Original Request: {data.get("query")}

    Create a FINAL recommendation report:
    - Top 3 signings (must be within the budget if specified: {data.get("budget_limit")})
    - Tactical justification (how they stop the opponent if applicable: {data.get("opponent_team")})
    - Youth potential (if wonderkids were requested)
    - Budget management strategy
    """

    response = model.generate_content(prompt)
    return response.text