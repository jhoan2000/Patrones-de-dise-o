from flask_restful import Resource, reqparse
from middleware.auth import token_required
from services.category_service import CategoryService
from repositories.category_repository import CategoryRepository

class CategoryController(Resource):
    def __init__(self):
        self.repository = CategoryRepository()
        self.category_service = CategoryService(self.repository)
        self.parser = self._setup_parser()
    
    def _setup_parser(self):
        parser = reqparse.RequestParser()
        parser.add_argument('name', type=str, required=True, help='Name of the category')
        return parser

    @token_required
    def get(self, category_id=None):
        try:
            if category_id is not None:
                category = self.category_service.get_category_by_id(category_id)
                if category:
                    return category.to_dict()
                return {'message': 'Category not found'}, 404
            
            categories = self.category_service.get_all_categories()
            return [category.to_dict() for category in categories]
        
        except Exception as e:
            return {'message': f'Error retrieving categories: {str(e)}'}, 500

    @token_required
    def post(self):
        args = self.parser.parse_args()
        
        try:
            category = self.category_service.create_category(args['name'])
            return {
                'message': 'Category added successfully', 
                'category': category.to_dict()
            }, 201
        except ValueError as e:
            return {'message': str(e)}, 400
        except Exception as e:
            return {'message': f'Error creating category: {str(e)}'}, 500

    @token_required
    def delete(self):
        args = self.parser.parse_args()
        category_name = args['name']
        
        try:
            success = self.category_service.delete_category(category_name)
            if success:
                return {'message': 'Category removed successfully'}, 200
            return {'message': 'Category not found'}, 404
        except ValueError as e:
            return {'message': str(e)}, 400
        except Exception as e:
            return {'message': f'Error deleting category: {str(e)}'}, 500