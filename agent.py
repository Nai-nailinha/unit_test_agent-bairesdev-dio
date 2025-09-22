import os
from langchain_openai import AzureChatOpenAI

def generate_tests(code: str, filename: str = "test_generated.py"):
    llm = AzureChatOpenAI(
        deployment_name=os.getenv("AZURE_DEPLOYMENT"),
        api_key=os.getenv("AZURE_OPENAI_KEY"),
        api_version="2024-05-01-preview",
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        temperature=0
    )

    prompt = f"""
    Gere um arquivo de testes unitários em Python usando pytest.
    O código alvo é:

    {code}

    Regras:
    - Primeira linha: import pytest
    - Crie funções def test_* para casos de sucesso e falha
    - Salve como {filename}
    """

    result = llm.invoke(prompt)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(result.content)
    print(f"Arquivo de teste gerado: {filename}")

if __name__ == "__main__":
    with open("examples/math_funcs.py", "r", encoding="utf-8") as f:
        code = f.read()
    generate_tests(code)
