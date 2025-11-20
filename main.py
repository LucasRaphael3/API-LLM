import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def config_api():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")

    genai.configure(api_key=api_key)

def obter_resposta(prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")

    # O Prompt define a "Personalidade" e o objetivo da IA
    prompt_sistema = (
        "Você é um professor de programação paciente. "
        "Explique o seguinte erro técnico como se eu tivesse 10 anos de idade, "
        "usando analogias do dia a dia. Seja breve.\n\n"
        f"Erro: {prompt}"
    )

    try:
        resposta = model.generate_content(prompt_sistema)
        return resposta.text
    except Exception as e:
        return f"Ocorreu um erro ao obter a resposta: {e}"
    
def main():
    print("--- Tradutor de Erros de Programação (EL5) ---")
    print("Cole o erro que você encontrou (ou 'sair' para fechar):")

    config_api()

    while True:
        user_input = input("\n>>> ")

        if user_input.lower() in ['sair', 'exit', 'quit']:
            print("Encerrando o programa. Até mais!")
            break

        if not user_input.strip():
            print("Por favor, insira um erro válido.")
            continue

        print("Consultando a ia ...")
        explicacao = obter_resposta(user_input)
        print(f"\nExplicação:\n{explicacao}")

if __name__ == "__main__":
    main()

