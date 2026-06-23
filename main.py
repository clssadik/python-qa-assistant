import requests
import os
from dotenv import load_dotenv
load_dotenv()

user = input("User prompt: ")
system = input("System prompt: ")

try:
    model = input("Model seçimi yapınız(flash or pro): ")
    if model == "pro":
        model = "deepseek-v4-pro"
    elif model == "flash":
        model = "deepseek-v4-flash"
    else:
        raise ValueError("Geçersiz model. Lütfen flash veya pro giriniz.")
except ValueError as e:
    print(e)
    model = "deepseek-v4-flash"

temp = float(input("Temperature( 0 - 2): ")) 
max_tokens = int(input("Max Tokens(1 — 8192): "))

URL = "https://api.deepseek.com/chat/completions"
head_params = {
    "Authorization": f"Bearer {os.environ.get('DEEPSEEK_API_KEY')}",
    "Content-Type": "application/json",

}
json_params = {
    "model": "deepseek-v4-flash",
    "messages": [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ],
    "thinking": {"type": "enabled"},
    "reasoning_effort": "high",
    "temperature": temp,
    "top_p": 1,
    "max_tokens": max_tokens,
    "stream": False,
}


response = requests.post(URL,headers=head_params,json=json_params)
response = response.json()
