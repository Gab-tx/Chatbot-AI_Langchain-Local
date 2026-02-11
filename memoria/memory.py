import json
from datetime import datetime
from pathlib import Path

FILE = "memoria/historico.json"

caminho = Path(FILE)

def save_message(sender, text):
    try:
        with open(caminho,'r',encoding='utf-8') as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "sender":sender,
        "text": text,
        "time": datetime.now().isoformat()
    })

    with open(caminho,"w",encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)