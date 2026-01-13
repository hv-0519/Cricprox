# ============================================================================
# FILE: app/utils/validators.py
# ============================================================================

"""
Input Validators
================
"""

import re
from functools import wraps
from flask import request, jsonify

def validate_email(email):
    '''Validate email format'''
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_match_format(format_type):
    '''Validate match format'''
    valid_formats = ['T20', 'ODI', 'TEST', 'T10', 'THE_100']
    return format_type in valid_formats

def validate_ball_event(data):
    '''Validate ball event data'''
    required_fields = ['innings', 'over', 'ball', 'batsman_striker_id', 'bowler_id', 'event_type']
    
    for field in required_fields:
        if field not in data:
            return False, f'Missing required field: {field}'
    
    # Validate event type
    valid_events = ['LEGAL_DELIVERY', 'WIDE', 'NO_BALL', 'BYE', 'LEG_BYE', 'WICKET']
    if data['event_type'] not in valid_events:
        return False, f'Invalid event type: {data["event_type"]}'
    
    return True, None

def validate_request_json(*required_fields):
    '''Decorator to validate JSON request'''
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not request.is_json:
                return jsonify({'error': 'Content-Type must be application/json'}), 400
            
            data = request.json
            for field in required_fields:
                if field not in data:
                    return jsonify({'error': f'Missing required field: {field}'}), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator