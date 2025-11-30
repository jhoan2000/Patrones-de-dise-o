from flask_restful import Resource, reqparse
from flask import request
from middleware.auth import token_required
from services.product_service import ProductService
from repositories.product_repository import ProductRepository
from repositories.category_repository import CategoryRepository

class ProductController(Resource):
    def __init__(self):
        self.product_repository = ProductRepository()
        self.category_repository = CategoryRepository()
        self.product_service = ProductService(self.product_repository, self.category_repository)
        self.parser = self._setup_parser()
    
    def _setup_parser(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help='Name of the product')
        parser.add_argument('category', type=str, required=True, help='Category of the product')
        parser.add_argument('price', type=float, required=True, help='Price of the product')
        return parser

    @token_required
    def get(self, product_id=None):
        category_filter = request.args.get('category')
        
        try:
            if category_filter:
                products = self.product_service.get_products_by_category(category_filter)
                return [product.to_dict() for product in products]
            
            if product_id is not None:
                product = self.product_service.get_product_by_id(product_id)
                if product:
                    return product.to_dict()
                return {'message': 'Product not found'}, 404
            
            products = self.product_service.get_all_products()
            return [product.to_dict() for product in products]
        
        except Exception as e:
            return {'message': f'Error retrieving products: {str(e)}'}, 500

    @token_required
    def post(self):
        args = self.parser.parse_args()
        
        try:
            product = self.product_service.create_product(
                name=args['name'],
                category=args['category'],
                price=args['price']
            )
            return {'message': 'Product added', 'product': product.to_dict()}, 201
        except ValueError as e:
            return {'message': str(e)}, 400
        except Exception as e:
            return {'message': f'Error creating product: {str(e)}'}, 500