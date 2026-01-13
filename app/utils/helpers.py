# ============================================================================
# FILE: app/utils/helpers.py
# ============================================================================

"""
Helper Functions
================
"""

from datetime import datetime, timedelta
import uuid

def generate_uuid():
    '''Generate UUID string'''
    return str(uuid.uuid4())

def format_overs(balls):
    '''Convert balls to overs format (e.g., 5.3)'''
    overs = balls // 6
    remaining_balls = balls % 6
    return float(f"{overs}.{remaining_balls}")

def parse_overs(overs_str):
    '''Parse overs string to balls'''
    overs_int = int(float(overs_str))
    balls_in_over = int((float(overs_str) - overs_int) * 10)
    return (overs_int * 6) + balls_in_over

def calculate_strike_rate(runs, balls):
    '''Calculate batting strike rate'''
    if balls == 0:
        return 0.0
    return round((runs / balls) * 100, 2)

def calculate_economy(runs, overs):
    '''Calculate bowling economy rate'''
    if overs == 0:
        return 0.0
    return round(runs / overs, 2)

def format_date(dt):
    '''Format datetime to readable string'''
    if not dt:
        return None
    return dt.strftime('%Y-%m-%d %H:%M:%S')

def get_match_result_text(winner_team, margin_runs=None, margin_wickets=None):
    '''Generate match result text'''
    if margin_runs:
        return f"{winner_team} won by {margin_runs} runs"
    elif margin_wickets:
        return f"{winner_team} won by {margin_wickets} wickets"
    else:
        return f"{winner_team} won"