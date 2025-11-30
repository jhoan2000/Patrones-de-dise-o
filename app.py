from flask import Flask
from flask_restful import Api
from controllers.auth_controller import AuthController
from controllers.product_controller import ProductController
from controllers.category_controller import CategoryController
from controllers.favorite_controller import FavoriteController

def create_app():
    app = Flask(__name__)
    api = Api(app)
    
    # Registrar recursos (Patrón Registry)
    api.add_resource(AuthController, '/auth')
    api.add_resource(ProductController, '/products', '/products/<int:product_id>')
    api.add_resource(CategoryController, '/categories', '/categories/<int:category_id>')
    api.add_resource(FavoriteController, '/favorites')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)