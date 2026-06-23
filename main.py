import requests
import os
from dotenv import load_dotenv
load_dotenv()

# user = input("User prompt: ")
# system = input("System prompt: ")


try:
    model = input("Model seçimi yapınız(flash or pro): ")
    if model == "pro":
        model = "deepseek-v4-pro"
        flag == False
    elif model == "flash":
        model = "deepseek-v4-flash"
        flag = False
    else:
        raise ValueError("Geçersiz model. Lütfen flash veya pro giriniz.")
except ValueError as e:
    print(e)
    model = "deepseek-v4-flash"

# URL = "https://api.deepseek.com/chat/completions"
# head_params = {
#     "Authorization": f"Bearer {os.environ.get('DEEPSEEK_API_KEY')}",
#     "Content-Type": "application/json",

# }
# json_params = {
#     "model": "deepseek-v4-flash",
#     "messages": [
#         {"role": "system", "content": system},
#         {"role": "user", "content": user},
#     ],
#     "thinking": {"type": "enabled"},
#     "reasoning_effort": "high",
#     "temperature": 0.7,
#     "top_p": 1,
#     "max_tokens": 1024,
#     "stream": False,
# }


# response = requests.post(URL,headers=head_params,json=json_params)
# print(response.json())