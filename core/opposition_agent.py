from config import model

def analyze_opponent(data: dict) -> str:
    opponent = data.get("opponent_team")
    if not opponent:
      return "No specific opponent requested. Focusing solely on generic tactical weaknesses."

    prompt = f"""
    You are an elite tactical analyst in football. 
    The manager is preparing to face: {opponent}.
    
    Provide a detailed 1-2 paragraph brief on {opponent}'s standard tactical setup, formation, and typical weaknesses.
    Suggest a counter-tactic framework to exploit their system.
    """
    
    return model.generate_content(prompt).text
