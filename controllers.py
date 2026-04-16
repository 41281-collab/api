from database import db
from models import Cachorro

class CachorroController:
    
    def criar_cachorro(dados):
        novo_dog = Cachorro(
            nome=dados.get('nome'),
            raca=dados.get('raca'),
            idade=dados.get('idade')
        )
        db.session.add(novo_dog)
        db.session.commit()
        return novo_dog.to_dict()

    def listar_todos():
        lista = Cachorro.query.all()
        return [dog.to_dict() for dog in lista]