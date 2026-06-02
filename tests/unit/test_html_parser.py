import pytest
from app.infrastructure.parsers.html_parser import HTMLParserService

def test_html_parser_extraction():
    parser = HTMLParserService()
    html = "<html><body><h1>Hello</h1><p>World</p></body></html>"
    segments = parser.extract_segments(html)
    
    assert len(segments) == 2
    assert segments[0]['text'] == "Hello"
    assert segments[1]['text'] == "World"

def test_html_parser_replacement():
    parser = HTMLParserService()
    html = "<html><body><h1>Hello</h1><p>World</p></body></html>"
    segments = parser.extract_segments(html)
    
    translations = {
        segments[0]['id']: "Hola",
        segments[1]['id']: "Mundo"
    }
    
    translated_html = parser.replace_segments(html, translations)
    assert "<h1>Hola</h1>" in translated_html
    assert "<p>Mundo</p>" in translated_html

def test_html_parser_preservation():
    parser = HTMLParserService()
    html = '<div class="container"><h1 id="title">Hello</h1><style>body{color:red;}</style></div>'
    segments = parser.extract_segments(html)
    
    # Check that it extracted Hello but ignored the style
    assert len(segments) == 1
    assert segments[0]['text'] == "Hello"
    
    # Verify reconstruction keeps classes and IDs
    translations = {segments[0]['id']: "Hola"}
    translated_html = parser.replace_segments(html, translations)
    
    assert 'class="container"' in translated_html
    assert 'id="title"' in translated_html
    assert '<style>body{color:red;}</style>' in translated_html
