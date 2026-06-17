from flask import Blueprint, request, jsonify
import jwt
import datetime
from db import supabase
from middlewares.auth_middleware import SECRET_KEY

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    response = supabase.table('users').select('*').eq('username', data['username']).eq('password', data['password']).execute()
    user = response.data

    if user:
        token = jwt.encode({
            'user': data['username'],
            'exp': datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
        }, SECRET_KEY, algorithm="HS256")
        return jsonify({'token': token})
    
    return jsonify({'message': 'Username atau password salah!'}), 401