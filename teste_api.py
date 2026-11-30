import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY nao encontrada no ambiente.")

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    contents="Resuma em 3 topicos curtos: Fotossintese e o processo pelo qual plantas usam luz solar, agua e gas carbonico para produzir glicose e liberar oxigenio.",
)
print(response.text)