from config import model

def audit_finances(scouted_players: str, data: dict) -> str:
    budget = data.get("budget_limit")
    if not budget:
        return scouted_players + "\n\n(CFO Note: No budget limit was specified, all suggestions were approved as viable.)"

    prompt = f"""
    You are the Chief Financial Officer (CFO) of a football club.
    
    Budget Limit: {budget}
    
    Analysis of Scouted Players:
    {scouted_players}

    Your job is to audit these player suggestions against the budget limit.
    - If a player's estimated market value clearly exceeds the budget, flag it or suggest looking for a cheaper alternative.
    - Categorize suggestions into 'Within Budget' and 'Risk/Over Budget'.
    - Be strict but constructive. If the scout suggested someone way too expensive, tell them to find a more realistic option.
    """

    response = model.generate_content(prompt)
    return response.text
