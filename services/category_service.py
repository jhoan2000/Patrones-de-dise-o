from typing import List, Optional
from models.categories import Category
from repositories.category_repository import CategoryRepository

class CategoryService:
    def __init__(self, repository: CategoryRepository):
        self.repository = repository
    
    def get_all_categories(self) -> List[Category]:
        return self.repository.find_all()
    
    def get_category_by_id(self, category_id: int) -> Optional[Category]:
        return self.repository.find_by_id(category_id)
    
    def get_category_by_name(self, name: str) -> Optional[Category]:
        return self.repository.find_by_name(name)
    
    def create_category(self, name: str) -> Category:
        if not name:
            raise ValueError("Category name is required")
        
        # Verificar si ya existe
        if self.get_category_by_name(name):
            raise ValueError("Category already exists")
        
        return self.repository.create(name)
    
    def delete_category(self, name: str) -> bool:
        if not name:
            raise ValueError("Category name is required")
        
        return self.repository.delete_by_name(name)