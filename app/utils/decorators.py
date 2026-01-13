# ============================================================================
# FILE: app/utils/decorators.py
# ============================================================================

"""
Custom Decorators
=================
"""

from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt_identity
from app.models import User

def premium_required(f):
    '''Require premium subscription'''
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user or not user.is_premium:
            return jsonify({'error': 'Premium subscription required'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

def role_required(*roles):
    '''Require specific user role'''
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user_id = get_jwt_identity()
            user = User.query.get(user_id)
            
            if not user or user.role not in roles:
                return jsonify({'error': 'Insufficient permissions'}), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def cache_response(timeout=300):
    '''Cache response in Redis'''
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            from flask import current_app
            import json
            
            # Create cache key
            cache_key = f"cache:{request.path}:{request.args.to_dict()}"
            
            # Try to get from cache
            cached = current_app.redis.get(cache_key)
            if cached:
                return json.loads(cached)
            
            # Execute function
            response = f(*args, **kwargs)
            
            # Cache response
            current_app.redis.setex(
                cache_key,
                timeout,
                json.dumps(response.get_json() if hasattr(response, 'get_json') else response)
            )
            
            return response
        return decorated_function
    return decorator