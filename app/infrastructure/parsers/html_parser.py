from bs4 import BeautifulSoup, NavigableString
from typing import List, Dict

class HTMLParserService:
    def __init__(self):
        # Tags that contain translatable text
        self.translatable_tags = {'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'td', 'th', 'a', 'button', 'span', 'label'}

    def extract_segments(self, html_content: str) -> List[Dict[str, str]]:
        soup = BeautifulSoup(html_content, 'html.parser')
        segments = []
        
        # Traverse and find translatable text nodes within valid tags
        for tag in soup.find_all(self.translatable_tags):
            for child in tag.children:
                if isinstance(child, NavigableString) and child.strip():
                    segments.append({
                        "id": str(id(child)),
                        "text": child.string.strip()
                    })
        return segments

    def replace_segments(self, html_content: str, translations: Dict[str, str]) -> str:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Traverse and replace
        for tag in soup.find_all(self.translatable_tags):
            for child in tag.children:
                if isinstance(child, NavigableString) and child.strip():
                    seg_id = str(id(child))
                    if seg_id in translations:
                        child.replace_with(translations[seg_id])
        return str(soup)
