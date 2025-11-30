from dataclasses import dataclass
from typing import Optional

@dataclass
class Category:
    id: Optional[int]
    name: str
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Category':
        return cls(
            id=data.get('id'),
            name=data['name']
        )