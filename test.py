import requests

API_KEY = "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"

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "deepseek/deepseek-chat",
    "messages": [
        {"role": "user", "content": "Say hello in one sentence"}
    ]
}

response = requests.post(url, headers=headers, json=data)

print(response.json()["choices"][0]["message"]["content"]) 