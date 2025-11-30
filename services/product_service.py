from typing import List, Optional
from models.products import Product
from repositories.product_repository import ProductRepository
from repositories.category_repository import CategoryRepository

class ProductService:
    def __init__(self, product_repository: ProductRepository, category_repository: CategoryRepository):
        self.product_repository = product_repository
        self.category_repository = category_repository
    
    def get_all_products(self) -> List[Product]:
        return self.product_repository.find_all()
    
    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.product_repository.find_by_id(product_id)
    
    def get_products_by_category(self, category: str) -> List[Product]:
        return self.product_repository.find_by_category(category)
    
    def create_product(self, name: str, category: str, price: float) -> Product:
        # Validaciones de negocio
        if not name or not category:
            raise ValueError("Name and category are required")
        
        if price <= 0:
            raise ValueError("Price must be positive")
        
        # Verificar si la categoría existe (Patrón Validator)
        if not self._category_exists(category):
            raise ValueError(f"Category '{category}' does not exist")
        
        return self.product_repository.create(name, category, price)
    
    def _category_exists(self, category_name: str) -> bool:
        """Método privado para validación de categoría"""
        categories = self.category_repository.find_all()
        return any(cat.name.lower() == category_name.lower() for cat in categories)