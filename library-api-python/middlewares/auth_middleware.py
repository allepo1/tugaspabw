from flask import request, jsonify
import jwt
from functools import wraps

SECRET_KEY = "rahasia_negara"

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token hilang!'}), 401
            
        try:
            token = token.split(" ")[1]
            jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        except Exception:
            return jsonify({'message': 'Token tidak valid atau kadaluarsa!'}), 401
            
        return f(*args, **kwargs)
    return decorated