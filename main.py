import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main() -> None:
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Erro: defina a variavel de ambiente GEMINI_API_KEY antes de executar.")
        return

    texto = input("Cole o texto de estudo para resumir:\n").strip()
    if not texto:
        print("Aviso: entrada vazia. Informe um texto para gerar o resumo.")
        return

    prompt = f"""Resuma o texto de estudo a seguir em topicos curtos e objetivos: {texto}"""

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=prompt,
        config=types.GenerateContentConfig(
            max_output_tokens=int(os.getenv("MAX_OUTPUT_TOKENS", "300")),
        ),
    )

    print("\n\tResumo em Topicos")
    print(response.text or "Nenhuma resposta textual foi retornada.")


if __name__ == "__main__":
    main()