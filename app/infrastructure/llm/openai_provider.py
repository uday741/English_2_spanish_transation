import logging
import time
from typing import List
from openai import OpenAI, RateLimitError
from app.domain.interfaces.translation import TranslationProvider
from app.infrastructure.config import settings

logger = logging.getLogger(__name__)

class OpenAIProvider(TranslationProvider):
    def __init__(self, model="gpt-4o"):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = model

    def _with_retry(self, func, *args, **kwargs):
        max_retries = 3
        for i in range(max_retries):
            try:
                return func(*args, **kwargs)
            except RateLimitError:
                if i == max_retries - 1:
                    raise
                time.sleep(2 ** i) # Exponential backoff
                logger.warning(f"Rate limit hit, retrying {i+1}...")

    def translate(self, text: str, target_lang: str) -> str:
        logger.info(f"Translating text using OpenAI: {self.model}")
        def _call():
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"Translate to {target_lang}. Preserve HTML structure."},
                    {"role": "user", "content": text}
                ]
            )
            return response.choices[0].message.content
        
        return self._with_retry(_call)

    def count_tokens(self, text: str) -> int:
        # Simplified token counting
        return len(text) // 4

    def estimate_cost(self, text: str) -> float:
        # Simplified cost estimation
        tokens = self.count_tokens(text)
        return (tokens / 1000) * 0.01 
