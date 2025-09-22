# 🤖 Agente de IA para geração de testes unitários (DIO Challenge)

Este projeto implementa um **agente em Python** que recebe um código como entrada e gera automaticamente testes unitários no formato `pytest`.

## 🚀 Funcionalidades
- Criação de arquivos `test_*.py` com casos de sucesso e falha
- Estrutura de testes iniciando com `import pytest`
- Exemplo incluso: funções `soma` e `divisao`

## 📦 Instalação
```bash
git clone https://github.com/seu-usuario/unit_test_agent.git
cd unit_test_agent
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

## ⚙️ Configuração

Crie um arquivo .env baseado no .env.example com suas credenciais do Azure OpenAI.

## ▶️ Como rodar
```bash
python agent.py
pytest
```
