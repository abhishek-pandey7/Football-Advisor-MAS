from .input_agent import parse_input
from .opposition_agent import analyze_opponent
from .tactics_agent import analyze_tactics
from .scouting_agent import scout_players
from .financial_agent import audit_finances
from .recommendation_agent import generate_recommendation

def run_agent(user_input: str):
    # Step 1: Intelligent parsing
    data = parse_input(user_input)

    # Step 2: Opposition analysis
    opposition_out = analyze_opponent(data)

    # Step 3: Tactical analysis
    tactics_out = analyze_tactics(data, opposition_out)

    # Step 4: Global Scouting
    scouting_out = scout_players(tactics_out, data)

    # Step 5: Financial Audit
    audit_out = audit_finances(scouting_out, data)

    # Step 6: Final Recommendation
    final_out = generate_recommendation(audit_out, data)

    return f"""
    --- TACTICAL & SCOUTING ANALYSIS REPORT ---
    
    [OPPOSITION BRIEF]
    {opposition_out}

    [TACTICAL BLUEPRINT]
    {tactics_out}

    [SCOUT'S SHORTLIST]
    {scouting_out}

    [FINANCIAL AUDIT (CFO)]
    {audit_out}

    [DIRECTOR'S FINAL RECOMMENDATION]
    {final_out}
    """