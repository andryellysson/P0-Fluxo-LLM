import os
from dataclasses import dataclass
from dotenv import load_dotenv
from src.exceptions import ConfiguracaoError

# Carrega variáveis do arquivo .env, sem sobrescrever variáveis já definidas no ambiente
load_dotenv()
MODELO_PADRAO = "gemini-3.5-flash-lite"
MAX_TOKENS_PADRAO = 300
TEMPERATURA_PADRAO = 0.2

@dataclass
class AppConfig:
    # Armazena os parâmetros validados que serão usados durante a execução
    api_key: str
    model_name: str
    max_output_tokens: int
    temperature: float


def carregar_configuracao() -> AppConfig:
    # Lê a chave da API do ambiente e bloqueia a execução se estiver vazia ou ausente
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        raise ConfiguracaoError(
            "Chave API ausente: defina a variavel GEMINI_API_KEY no arquivo .env ou no terminal."
        )

    # Lê o nome do modelo com fallback para o modelo padrão configurado no projeto
    model_name = (os.getenv("GEMINI_MODEL") or MODELO_PADRAO).strip()
    if not model_name:
        raise ConfiguracaoError(
            "Configuracao invalida: GEMINI_MODEL nao pode ficar vazio."
        )

    # Valida MAX_OUTPUT_TOKENS para garantir um número inteiro positivo
    raw_tokens = (os.getenv("MAX_OUTPUT_TOKENS") or str(MAX_TOKENS_PADRAO)).strip()
    try:
        max_output_tokens = int(raw_tokens)
    except ValueError as exc:
        raise ConfiguracaoError(
            f"Configuracao invalida: MAX_OUTPUT_TOKENS ('{raw_tokens}') deve ser um numero inteiro."
        ) from exc

    if max_output_tokens <= 0:
        raise ConfiguracaoError(
            "Configuracao invalida: MAX_OUTPUT_TOKENS deve ser maior que zero."
        )

    # Valida GEMINI_TEMPERATURE como número decimal dentro da faixa aceita (0.0 a 2.0)
    raw_temp = (os.getenv("GEMINI_TEMPERATURE") or str(TEMPERATURA_PADRAO)).strip().replace(",", ".")
    try:
        temperature = float(raw_temp)
    except ValueError as exc:
        raise ConfiguracaoError(
            f"Configuracao invalida: GEMINI_TEMPERATURE ('{raw_temp}') deve ser um numero."
        ) from exc

    if not (0.0 <= temperature <= 2.0):
        raise ConfiguracaoError(
            "Configuracao invalida: GEMINI_TEMPERATURE deve ficar entre 0.0 e 2.0."
        )

    return AppConfig(
        api_key=api_key,
        model_name=model_name,
        max_output_tokens=max_output_tokens,
        temperature=temperature,
    )