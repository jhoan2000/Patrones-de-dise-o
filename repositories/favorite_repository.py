from typing import List
from models.favorites import Favorite
from repositories.base_repository import BaseRepository

class FavoriteRepository(BaseRepository[Favorite]):
    def get_collection_name(self) -> str:
        return 'favorites'
    
    def to_entity(self, data: dict) -> Favorite:
        return Favorite.from_dict(data)
    
    def from_entity(self, entity: Favorite) -> dict:
        return entity.to_dict()
    
    def find_by_user_id(self, user_id: int) -> List[Favorite]:
        """Patrón Strategy - Filtrado por user_id"""
        favorites = self.find_all()
        return [fav for fav in favorites if fav.user_id == user_id]
    
    def find_by_user_and_product(self, user_id: int, product_id: int) -> List[Favorite]:
        """Búsqueda específica por usuario y producto"""
        favorites = self.find_all()
        return [fav for fav in favorites if fav.user_id == user_id and fav.product_id == product_id]
    
    def delete_by_user_and_product(self, user_id: int, product_id: int) -> bool:
        """Eliminación específica por usuario y producto"""
        favorites = self.find_all()
        original_count = len(favorites)
        
        updated_favorites = [
            fav for fav in favorites 
            if not (fav.user_id == user_id and fav.product_id == product_id)
        ]
        
        if len(updated_favorites) < original_count:
            data = self._load_data()
            data['favorites'] = [self.from_entity(fav) for fav in updated_favorites]
            self._save_data(data)
            return True
        return False
    
    def create(self, user_id: int, product_id: int) -> Favorite:
        """Factory Method - Creación de favoritos"""
        favorite = Favorite(id=None, user_id=user_id, product_id=product_id)
        return super().create(favorite)