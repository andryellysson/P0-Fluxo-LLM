import logging
from src.exceptions import EntradaInvalidaError

logger = logging.getLogger(__name__)


def ler_texto_entrada() -> str:
    # Exibe o cabeçalho e lê o texto do usuário no terminal
    print("\n\tResumidor de Textos de Estudo\n")
    texto = input("Cole o texto de estudo para resumir:\n").strip()

    # Bloqueia entrada vazia antes de realizar qualquer chamada externa à API
    if not texto:
        raise EntradaInvalidaError(
            "Entrada vazia: informe um texto valido para gerar o resumo."
        )
    return texto


def exibir_resumo(resumo: str) -> None:
    # Formata e imprime o resultado final retornado pela LLM
    print("\n\tResumo em Topicos\n")
    print(resumo)