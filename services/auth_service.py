from config.settings import Config

class AuthService:
    def authenticate(self, username: str, password: str) -> str:
        """Servicio de autenticación - Lógica centralizada"""
        if username == 'student' and password == 'desingp':
            return Config.SECRET_TOKEN
        raise ValueError("Invalid credentials")
    
    def validate_token(self, token: str) -> bool:
        """Validación de token reutilizable"""
        return token == Config.SECRET_TOKEN