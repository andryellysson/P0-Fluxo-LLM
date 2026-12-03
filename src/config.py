import os
from dataclasses import dataclass
from dotenv import load_dotenv
from src.exceptions import ConfiguracaoError

# frozen=True torna o objeto imutável depois de criado, evitando alterações acidentais durante a execução
@dataclass(frozen=True)
class AppConfig:
    api_key: str
    model_name: str
    max_output_tokens: int


def carregar_configuracao() -> AppConfig:
    # Carrega variáveis definidas no arquivo local .env (se existir) para o ambiente do processo
    load_dotenv()

    # Lê e valida a chave de acesso da API
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise ConfiguracaoError(
            "Chave API ausente: defina a variavel GEMINI_API_KEY no arquivo .env ou no terminal."
        )

    # Lê o nome do modelo
    model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
    if not model_name:
        raise ConfiguracaoError("Configuracao invalida: GEMINI_MODEL nao pode estar vazio.")

    # Lê e converte o limite máximo de tokens da resposta para inteiro positivo
    tokens_raw = os.getenv("MAX_OUTPUT_TOKENS", "300").strip()
    try:
        max_tokens = int(tokens_raw)
        if max_tokens <= 0:
            raise ValueError
    except ValueError as exc:
        raise ConfiguracaoError(
            f"Configuracao invalida: MAX_OUTPUT_TOKENS ('{tokens_raw}') deve ser um numero inteiro positivo."
        ) from exc

    # Retorna todas as configurações validadas agrupadas em um único objeto
    return AppConfig(
        api_key=api_key,
        model_name=model_name,
        max_output_tokens=max_tokens,
    )