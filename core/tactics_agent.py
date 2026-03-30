from config import model

def analyze_tactics(data: dict, opposition_analysis: str) -> str:
    prompt = f"""
    You are a football tactical analyst.

    Manager's Core Request: {data.get("core_request")}
    
    Opposition Analysis Context:
    {opposition_analysis}

    Analyze the situation and identify:
    - Formation or System Tweaks required to fix the team or beat the specified opponent.
    - Tactical weaknesses to address.
    - Exact player profile roles (e.g., Target Man, Inverted Fullback, Ball Winning Midfielder) needed to solve this.
    """

    response = model.generate_content(prompt)
    return response.text