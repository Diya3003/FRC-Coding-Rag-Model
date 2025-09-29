import requests
import json

def download_model():
    print("Downloading llama3.2 model...")
    
    url = "http://localhost:11434/api/pull"
    data = {"name": "llama3.2"}
    
    response = requests.post(url, json=data, stream=True)
    
    for line in response.iter_lines():
        if line:
            progress = json.loads(line)
            if "status" in progress:
                print(f"Status: {progress['status']}")
            if "completed" in progress and "total" in progress:
                percent = (progress["completed"] / progress["total"]) * 100
                print(f"Progress: {percent:.1f}%")

if __name__ == "__main__":
    download_model()