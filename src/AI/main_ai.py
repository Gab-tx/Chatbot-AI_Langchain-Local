from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document
from langchain.chat_models import init_chat_model
from langchain_community.vectorstores import Chroma
from pathlib import Path
from langchain_core.messages import SystemMessage, HumanMessage

llm = init_chat_model(model='ollama:gemma2:2b')

def ai_response(human_text):

    system_instructions = Path('src/AI/system_instructions.md')

    with open(system_instructions,'r',encoding='utf-8') as file:
        instructions = file.read()

    prompt =  [
        SystemMessage(content=instructions),
        HumanMessage(content=human_text)
    ]
    response = llm.invoke(prompt)
    return response.content