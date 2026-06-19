import requests
import sys
import os

sys.path.append(os.getcwd())

API_BASE = "http://localhost:8000/api/v1"
INPUT_FILE = "input/demo.html"
OUTPUT_FILE = "output/demo_es.html"

def get_token():
    response = requests.post(
        f"{API_BASE}/token",
        data={"username": "user", "password": "password"}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    raise Exception("Authentication failed")

def run_test():
    # 1. Authenticate
    token = get_token()
    print("Authentication successful.")

    # 2. Upload
    with open(INPUT_FILE, "rb") as f:
        files = {"file": f}
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{API_BASE}/documents/upload", files=files, headers=headers)
        
    print(f"Upload Response: {response.status_code} - {response.json()}")
    
    if response.status_code != 200:
        print("Upload failed.")
        return

    # 3. Simulate translation workflow (as per previous implementation)
    from app.infrastructure.parsers.html_parser import HTMLParserService
    parser = HTMLParserService()
    with open(INPUT_FILE, "r") as f:
        html = f.read()
    
    segments = parser.extract_segments(html)
    # Simulate translation logic
    translations = {seg['id']: f"[Translated] {seg['text']}" for seg in segments}
    translated = parser.replace_segments(html, translations)
    
    with open(OUTPUT_FILE, "w") as f:
        f.write(translated)
    
    print(f"Translation saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    run_test()
