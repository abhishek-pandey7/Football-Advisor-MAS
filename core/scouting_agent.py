from config import model

def scout_players(tactical_info: str, data: dict) -> str:
    wonderkid_rule = ""
    if data.get("wonderkid_only"):
        wonderkid_rule = "STRICT FILTER APPLIED: You MUST ONLY suggest U-21 'Wonderkid' players with extremely high potential. You are explicitly forbidden from suggesting fully established older stars."
    
    prompt = f"""
    You are a global football head scout.

    Based on this tactical blueprint:
    {tactical_info}

    {wonderkid_rule}

    Suggest 5 real, currently active football players worldwide who perfectly fit these needs.
    Include reasonably estimated market values for them in Euros.
    Format clearly and include:
    - Name
    - Age
    - Position
    - Club
    - Estimated Market Value
    - Why they fit the tactic perfectly
    """

    response = model.generate_content(prompt)
    return response.text