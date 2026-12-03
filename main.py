import sys
from src.cli import exibir_resumo, ler_texto_entrada
from src.config import carregar_configuracao
from src.exceptions import ResumidorError
from src.llm_service import gerar_resumo


def main() -> int:
    try:
        # Carrega e valida as configurações e credenciais
        config = carregar_configuracao()

        # Lê e valida o texto de entrada do usuário
        texto = ler_texto_entrada()

        # Envia o texto ao modelo e obtém o resumo tratado
        resumo = gerar_resumo(texto, config)

        # Exibe o resumo no terminal
        exibir_resumo(resumo)

        return 0
    except ResumidorError as exc:
        # Captura qualquer erro esperado da aplicação e mostra o aviso
        print(f"\n[Aviso] {exc}")
        
        return 1
    except KeyboardInterrupt:
        # Trata interrupção feita pelo o usuário
        print("\n[Aviso] Execucao cancelada pelo usuario.")
        return 130


if __name__ == "__main__":
    sys.exit(main())