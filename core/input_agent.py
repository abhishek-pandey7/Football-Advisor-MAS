import json
from config import model

def parse_input(user_input: str) -> dict:
    prompt = f"""
    You are an expert football data extractor.
    Extract the following constraints from this user query:
    1. "budget_limit": (string or null) The maximum financial budget allowed, if any.
    2. "wonderkid_only": (boolean) True if they specifically ask for young players, U-21, academy, or wonderkids.
    3. "opponent_team": (string or null) The name of the specific opponent team they are preparing to face, if any.
    4. "core_request": (string) The main tactical query or deficiency they are trying to fix.

    User Query: "{user_input}"

    Return ONLY a valid JSON object matching these strictly. Do not include markdown blocks like ```json. Just raw parsable JSON.
    """
    
    response = model.generate_content(prompt)
    try:
        # Clean the output heavily to guarantee JSON decoding
        cleaned = response.text.strip('`').replace('json\n', '').strip()
        data = json.loads(cleaned)
        data['query'] = user_input # Retain original query globally
        return data
    except Exception as e:
        # Fallback to defaults to prevent pipeline crash
        return {
            "budget_limit": None,
            "wonderkid_only": False,
            "opponent_team": None,
            "core_request": user_input,
            "query": user_input
        }
