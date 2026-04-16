from flask import Blueprint, request, jsonify
from controllers import CachorroController

dog_routes = Blueprint('dog_routes', __name__)

@dog_routes.route('/cachorros', methods=['POST'])
def post_cachorro():
    dados = request.get_json()
    resultado = CachorroController.criar_cachorro(dados)
    return jsonify(resultado), 201

@dog_routes.route('/cachorros', methods=['GET'])
def get_cachorros():
    todos = CachorroController.listar_todos()
    return jsonify(todos), 200