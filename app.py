from flask import Flask
from database import db
from routes import dog_routes

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///meus_cachorros.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(dog_routes)


with app.app_context():
    db.create_all()
    print("O banco de dados foi criado (ou já existia)!")

if __name__ == '__main__':
    
    app.run(debug=True, port=5000)