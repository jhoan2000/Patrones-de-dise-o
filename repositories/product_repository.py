from typing import List, Optional
from models.products import Product
from repositories.base_repository import BaseRepository

class ProductRepository(BaseRepository[Product]):
    def get_collection_name(self) -> str:
        return 'products'
    
    def to_entity(self, data: dict) -> Product:
        return Product.from_dict(data)
    
    def from_entity(self, entity: Product) -> dict:
        return entity.to_dict()
    
    def find_by_category(self, category: str) -> List[Product]:
        """Patrón Strategy - Filtrado específico por categoría"""
        products = self.find_all()
        return [product for product in products if product.category.lower() == category.lower()]
    
    def find_by_name(self, name: str) -> Optional[Product]:
        products = self.find_all()
        return next((product for product in products if product.name.lower() == name.lower()), None)
    
    def create(self, name: str, category: str, price: float) -> Product:
        """Factory Method - Creación de productos"""
        product = Product(id=None, name=name, category=category, price=price)
        return super().create(product)