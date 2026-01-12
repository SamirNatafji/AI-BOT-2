import requests

def test_ollama():
    try:
        response = requests.post(
            'http://localhost:11434/api/generate',
            json={
                'model': 'phi',
                'prompt': 'Hello',
                'stream': False
            },
            timeout=10
        )
        if response.status_code == 200:
            print("Ollama is running and responding.")
        else:
            print(f"Ollama responded with status {response.status_code}.")
    except requests.exceptions.RequestException as e:
        print(f"Ollama is not running or not accessible: {e}")

if __name__ == "__main__":
    test_ollama()
