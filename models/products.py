from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    id: Optional[int]
    name: str
    price: float
    category: str
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Product':
        return cls(
            id=data.get('id'),
            name=data['name'],
            price=data['price'],
            category=data['category']
        )