from flask_restful import Resource, reqparse
from services.auth_service import AuthService

class AuthController(Resource):
    def __init__(self):
        self.auth_service = AuthService()
        self.parser = self._setup_parser()
    
    def _setup_parser(self):
        parser = reqparse.RequestParser()
        parser.add_argument('username', type=str, required=True, help='Username is required')
        parser.add_argument('password', type=str, required=True, help='Password is required')
        return parser
    
    def post(self):
        args = self.parser.parse_args()
        
        try:
            token = self.auth_service.authenticate(args['username'], args['password'])
            return {'token': token}, 200
        except ValueError as e:
            return {'message': str(e)}, 401