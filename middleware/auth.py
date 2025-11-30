from functools import wraps
from flask import request
from services.auth_service import AuthService

def token_required(f):
    """Decorator para requerir autenticación en endpoints"""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_service = AuthService()
        token = request.headers.get('Authorization')
        
        if not token:
            return {'message': 'Unauthorized access token not found'}, 401
        
        if not auth_service.validate_token(token):
            return {'message': 'Unauthorized invalid token'}, 401
        
        return f(*args, **kwargs)
    return decorated