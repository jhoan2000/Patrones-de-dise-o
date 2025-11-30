from flask_restful import Resource, reqparse
from flask import request
from middleware.auth import token_required
from services.favorite_service import FavoriteService
from repositories.favorite_repository import FavoriteRepository
from repositories.product_repository import ProductRepository

class FavoriteController(Resource):
    def __init__(self):
        self.favorite_repository = FavoriteRepository()
        self.product_repository = ProductRepository()
        self.favorite_service = FavoriteService(self.favorite_repository, self.product_repository)
        self.parser = self._setup_parser()
    
    def _setup_parser(self):
        parser = reqparse.RequestParser()
        parser.add_argument('user_id', type=int, required=True, help='User ID is required')
        parser.add_argument('product_id', type=int, required=True, help='Product ID is required')
        return parser

    @token_required
    def get(self):
        user_id = request.args.get('user_id', type=int)
        if not user_id:
            return {'message': 'user_id parameter is required'}, 400
        
        try:
            favorites = self.favorite_service.get_user_favorites(user_id)
            return [favorite.to_dict() for favorite in favorites]
        except Exception as e:
            return {'message': f'Error retrieving favorites: {str(e)}'}, 500

    @token_required
    def post(self):
        args = self.parser.parse_args()
        
        try:
            favorite = self.favorite_service.add_favorite(args['user_id'], args['product_id'])
            return {
                'message': 'Product added to favorites',
                'favorite': favorite.to_dict()
            }, 201
        except ValueError as e:
            return {'message': str(e)}, 400
        except Exception as e:
            return {'message': f'Error adding favorite: {str(e)}'}, 500

    @token_required
    def delete(self):
        args = self.parser.parse_args()
        
        try:
            success = self.favorite_service.remove_favorite(args['user_id'], args['product_id'])
            if success:
                return {'message': 'Product removed from favorites'}, 200
            return {'message': 'Favorite not found'}, 404
        except Exception as e:
            return {'message': f'Error removing favorite: {str(e)}'}, 500