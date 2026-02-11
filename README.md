# 🤖 Mini Chatbot Local para WhatsApp

Mini-projeto de estudo focado na criação de um chatbot com modelo de IA local que responde automaticamente no WhatsApp.  
O objetivo principal é aprendizado prático, experimentação e evolução das habilidades com integrações, APIs e ferramentas modernas.

> ⚠️ Projeto em fase inicial — algumas funcionalidades ainda não estão completas (ex: histórico de conversas).

---

## 📌 Sobre o Projeto

Este projeto implementa um assistente simples que:

- Recebe mensagens do WhatsApp
- Processa usando um modelo local via LangChain
- Retorna respostas automáticas

A proposta não é ser uma solução pronta para produção, mas sim um laboratório de testes e aprendizado.

---

## 🚧 Status Atual

- ✅ Integração básica funcionando
- ✅ Respostas automáticas
- ❌ Histórico de conversas ainda não implementado
- ❌ Estrutura ainda em evolução

---

## 🧰 Tecnologias Utilizadas

- **LangChain** — Orquestração do fluxo com IA
- **FastAPI** — API simples para receber requisições
- **Ngrok** — Exposição do servidor local
- **Whapi** — Integração com WhatsApp
- **uv** — Gerenciamento e criação de ambiente

---

## ⚙️ Requisitos

- Python instalado
- Ambiente virtual (uv)
- Conta/configuração no Whapi
- Ngrok configurado

---

## 🚀 Instalação do Ambiente

```bash
# criar o ambiente virtual
uv venv

# ativar o ambiente
source .venv/bin/activate   # linux/mac
.venv\Scripts\activate      # windows

# sincronizar dependências do pyproject.toml
uv sync

