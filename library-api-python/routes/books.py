from flask import Blueprint, request, jsonify
from db import supabase
from middlewares.auth_middleware import token_required

books_bp = Blueprint('books', __name__)

@books_bp.route('/', methods=['GET'])
def get_books():
    response = supabase.table('books').select('*').execute()
    return jsonify(response.data)

@books_bp.route('/', methods=['POST'])
@token_required
def add_book():
    data = request.get_json()
    
    supabase.table('books').insert({
        'title': data['title'],
        'author': data['author'],
        'stock': data['stock']
    }).execute()
    
    return jsonify({'message': 'Buku berhasil ditambah'}), 201