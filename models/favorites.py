from dataclasses import dataclass
from typing import Optional

@dataclass
class Favorite:
    id: Optional[int]
    user_id: int
    product_id: int
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "product_id": self.product_id
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Favorite':
        return cls(
            id=data.get('id'),
            user_id=data['user_id'],
            product_id=data['product_id']
        )