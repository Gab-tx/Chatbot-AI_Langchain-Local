from fastapi import FastAPI, Request
from src.whapi import send_message
from memoria.memory import save_message
import json

app = FastAPI()

@app.get("/")
async def root():
    return {"status":"Online"}

@app.post("/webhook")
async def webhook(request:Request):
    data = await request.json()

    messages = data.get("messages",[])
    if not messages:
        return {"ok":True}
    
    msg = messages[0]

    from_me = msg.get("from_me",False)
    if from_me:
        return{"ok":True}
    
    sender = msg.get("chat_id") or msg.get("from")

    is_group = sender and "@g.us" in sender
    if is_group:
        return {"ok":True}
    
    name = msg.get("from_name","Sem nome")
    text = msg.get("text",{}).get("body")

    info = f"""
From: {sender} - {name}
From_me: {from_me}

Texto: {text}

"""
    
    print(info)

    try:
        if text:
            save_message(sender,text)
            send_message(sender,text)

    except Exception as e:
        pass

    return {"ok":True}
