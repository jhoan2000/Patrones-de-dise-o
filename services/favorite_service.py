from typing import List
from models.favorites import Favorite
from repositories.favorite_repository import FavoriteRepository
from repositories.product_repository import ProductRepository

class FavoriteService:
    def __init__(self, favorite_repository: FavoriteRepository, product_repository: ProductRepository):
        self.favorite_repository = favorite_repository
        self.product_repository = product_repository
    
    def get_user_favorites(self, user_id: int) -> List[Favorite]:
        return self.favorite_repository.find_by_user_id(user_id)
    
    def add_favorite(self, user_id: int, product_id: int) -> Favorite:
        # Validar que el producto existe
        product = self.product_repository.find_by_id(product_id)
        if not product:
            raise ValueError("Product not found")
        
        # Verificar si ya está en favoritos
        existing = self.favorite_repository.find_by_user_and_product(user_id, product_id)
        if existing:
            raise ValueError("Product already in favorites")
        
        return self.favorite_repository.create(user_id, product_id)
    
    def remove_favorite(self, user_id: int, product_id: int) -> bool:
        return self.favorite_repository.delete_by_user_and_product(user_id, product_id)