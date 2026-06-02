from abc import ABC, abstractmethod
from typing import Dict, Any

class TranslationProvider(ABC):
    @abstractmethod
    def translate(self, text: str, target_lang: str) -> str:
        pass

    @abstractmethod
    def estimate_cost(self, text: str) -> float:
        pass

    @abstractmethod
    def count_tokens(self, text: str) -> int:
        pass
