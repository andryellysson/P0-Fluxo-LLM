import logging
from google import genai
from google.genai import errors, types
from src.config import AppConfig
from src.exceptions import ServicoLLMError

logger = logging.getLogger(__name__)


def montar_prompt(texto: str) -> str:
    # Isola a instrução enviada ao modelo para facilitar ajustes futuros sem mexer na chamada da API
    return f"""Resuma o texto de estudo a seguir em topicos curtos, claros e objetivos em portugues para facilitar uma revisao rapida:

{texto}"""


def gerar_resumo(texto: str, config: AppConfig) -> str:
    # Prepara o prompt final e inicializa o cliente
    prompt = montar_prompt(texto)
    client = genai.Client(api_key=config.api_key)

    # Registra apenas metadados e contagens seguras, sem expor chave, texto ou prompt
    logger.info(
        "Iniciando geracao de resumo | modelo=%s | temperatura=%s | caracteres_entrada=%d",
        config.model_name,
        config.temperature,
        len(texto),
    )

    try:
        # Envia a requisição síncrona de geração de texto respeitando o modelo e os parâmetros configurados
        response = client.models.generate_content(
            model=config.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=config.max_output_tokens,
                temperature=config.temperature,
            ),
        )
    except errors.APIError as exc:
        # Traduz códigos HTTP retornados pela API em mensagens amigáveis para o usuário
        status = getattr(exc, "code", None)
        if status == 404:
            raise ServicoLLMError(
                f"Modelo nao encontrado: verifique se '{config.model_name}' esta disponivel na sua conta."
            ) from exc
        if status == 429:
            raise ServicoLLMError(
                "Limite de requisicoes atingido (429). Aguarde um instante e tente novamente."
            ) from exc
        if status in (500, 502, 503, 504):
            raise ServicoLLMError(
                "Servico temporariamente indisponivel. Tente novamente em alguns instantes."
            ) from exc
        raise ServicoLLMError(
            "Erro retornado pela API do modelo."
        ) from exc
    except TimeoutError as exc:
        # Captura estouro de tempo de espera da conexão
        raise ServicoLLMError(
            "Tempo limite excedido (timeout) ao aguardar resposta do servidor."
        ) from exc
    except OSError as exc:
        # Captura erro de conexão com a internet
        raise ServicoLLMError(
            "Falha de rede: nao foi possivel conectar ao servico. Verifique sua conexao com a internet."
        ) from exc
    except Exception as exc:
        # Quando não cair nas outras exceções imprime essa mensagem
        raise ServicoLLMError(
            "Ocorreu uma falha inesperada durante a comunicacao com o modelo."
        ) from exc

    # Garante que o modelo devolveu texto útil antes de retornar para exibição
    resultado = (response.text or "").strip()
    if not resultado:
        raise ServicoLLMError(
            "Resposta vazia ou inesperada: o modelo nao retornou conteudo textual."
        )

    logger.info(
        "Resumo concluido com sucesso | caracteres_saida=%d",
        len(resultado),
    )
    return resultado