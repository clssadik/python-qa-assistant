import requests
import os
from dotenv import load_dotenv
load_dotenv()

URL = "https://api.deepseek.com/chat/completions"
head_params = {
    "Authorization": f"Bearer {os.environ.get('DEEPSEEK_API_KEY')}",
    "Content-Type": "application/json",

}
json_params = {
    "model": "deepseek-v4-pro",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Merhaba, bugün nasılsın?"},
    ],
    "thinking": {"type": "enabled"},
    "reasoning_effort": "high",
    "temperature": 0.7,
    "top_p": 1,
    "max_tokens": 1024,
    "stream": False,
}


response = requests.post(URL,headers=head_params,json=json_params)
print(response.json())