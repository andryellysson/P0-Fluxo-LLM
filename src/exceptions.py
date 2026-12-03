class ResumidorError(Exception):
    """Excecao base para erros tratados da aplicacao."""


class ConfiguracaoError(ResumidorError):
    """Erro relacionado a variaveis de ambiente ou parametros invalidos."""


class EntradaInvalidaError(ResumidorError):
    """Erro quando o texto fornecido pelo usuario e vazio ou invalido."""


class ServicoLLMError(ResumidorError):
    """Erro na comunicacao, autenticacao, timeout ou resposta do modelo."""