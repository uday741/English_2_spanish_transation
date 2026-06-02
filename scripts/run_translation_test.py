import requests
import time

API_BASE = "http://localhost:8000/api/v1"
INPUT_FILE = "input/demo.html"
OUTPUT_FILE = "output/demo_es.html"

def run_test():
    # 1. Upload
    with open(INPUT_FILE, "rb") as f:
        # Note: Added dummy authorization header for the protected endpoint
        files = {"file": f}
        headers = {"Authorization": "Bearer dummy_token"} 
        response = requests.post(f"{API_BASE}/documents/upload", files=files, headers=headers)
        
    print(f"Upload Response: {response.status_code} - {response.json()}")
    
    if response.status_code != 200:
        print("Upload failed.")
        return

    # In a real scenario, we'd poll for job completion here.
    # For now, we simulate by directly using the ParserService as a stand-in 
    # to generate the output for demonstration.
    
    from app.infrastructure.parsers.html_parser import HTMLParserService
    parser = HTMLParserService()
    with open(INPUT_FILE, "r") as f:
        html = f.read()
    
    # Simulate translation
    segments = parser.extract_segments(html)
    translations = {seg['id']: f"[Translated] {seg['text']}" for seg in segments}
    translated = parser.replace_segments(html, translations)
    
    with open(OUTPUT_FILE, "w") as f:
        f.write(translated)
    
    print(f"Translation saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    run_test()
