from typing import List, Optional
from models.categories import Category
from repositories.base_repository import BaseRepository

class CategoryRepository(BaseRepository[Category]):
    def get_collection_name(self) -> str:
        return 'categories'
    
    def to_entity(self, data: dict) -> Category:
        return Category.from_dict(data)
    
    def from_entity(self, entity: Category) -> dict:
        return entity.to_dict()
    
    def find_by_name(self, name: str) -> Optional[Category]:
        """Patrón Strategy - Búsqueda por nombre"""
        categories = self.find_all()
        return next((category for category in categories if category.name.lower() == name.lower()), None)
    
    def delete_by_name(self, name: str) -> bool:
        """Eliminación por nombre en lugar de ID"""
        category = self.find_by_name(name)
        if category:
            return self.delete(category.id)
        return False
    
    def create(self, name: str) -> Category:
        """Factory Method - Creación de categorías"""
        category = Category(id=None, name=name)
        return super().create(category)