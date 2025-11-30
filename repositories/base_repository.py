from abc import ABC, abstractmethod
from typing import List, TypeVar, Generic, Optional
import json
from config.settings import Config

T = TypeVar('T')

class BaseRepository(ABC, Generic[T]):
    def __init__(self, db_file: str = Config.DB_FILE):
        self.db_file = db_file
    
    def _load_data(self) -> dict:
        try:
            with open(self.db_file, 'r') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            # Return empty structure if file doesn't exist or is invalid
            return {'products': [], 'categories': [], 'favorites': []}
    
    def _save_data(self, data: dict):
        with open(self.db_file, 'w') as file:
            json.dump(data, file, indent=4)
    
    @abstractmethod
    def get_collection_name(self) -> str:
        pass
    
    @abstractmethod
    def to_entity(self, data: dict) -> T:
        pass
    
    @abstractmethod
    def from_entity(self, entity: T) -> dict:
        pass
    
    def find_all(self) -> List[T]:
        data = self._load_data()
        collection = data.get(self.get_collection_name(), [])
        return [self.to_entity(item) for item in collection]
    
    def find_by_id(self, entity_id: int) -> Optional[T]:
        entities = self.find_all()
        return next((entity for entity in entities if getattr(entity, 'id') == entity_id), None)
    
    def create(self, entity: T) -> T:
        data = self._load_data()
        collection = data.get(self.get_collection_name(), [])
        
        # Generate new ID (Patrón ID Generation)
        existing_ids = [item.get('id', 0) for item in collection if item.get('id') is not None]
        new_id = max(existing_ids) + 1 if existing_ids else 1
        
        # Set ID and convert to dict
        entity.id = new_id
        entity_dict = self.from_entity(entity)
        collection.append(entity_dict)
        
        data[self.get_collection_name()] = collection
        self._save_data(data)
        
        return entity
    
    def delete(self, entity_id: int) -> bool:
        data = self._load_data()
        collection = data.get(self.get_collection_name(), [])
        
        original_length = len(collection)
        collection = [item for item in collection if item.get('id') != entity_id]
        
        if len(collection) < original_length:
            data[self.get_collection_name()] = collection
            self._save_data(data)
            return True
        return False