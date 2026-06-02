from abc import ABC, abstractmethod
from typing import List

class IEmbeddingService(ABC):
    @abstractmethod
    def get_embedding(self, text: str) -> List[float]:
        pass
