import requests
from src.config import API_KEY
from src.AI.main_ai import ai_response

url = "https://gate.whapi.cloud/messages/text"


def send_message(to:str,human_text:str):
    headers= {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "to":to,
        "body":ai_response(human_text)
    }

    response = requests.post(url,headers=headers,json=payload)
    return response.json()
