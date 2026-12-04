import os
import unittest
from unittest.mock import MagicMock, patch

from src.cli import ler_texto_entrada
from src.config import AppConfig, carregar_configuracao
from src.exceptions import ConfiguracaoError, EntradaInvalidaError
from src.llm_service import gerar_resumo, montar_prompt


class TestLocal(unittest.TestCase):
    @patch("builtins.input", return_value="   ")
    def test_entrada_vazia(self, mock_input):
        # Garante que texto vazio ou só com espaços levanta EntradaInvalidaError
        with self.assertRaises(EntradaInvalidaError):
            ler_texto_entrada()

    def test_prompt(self):
        # Confirma que o prompt preparado contém o texto de estudo
        prompt = montar_prompt("A fotossintese converte luz em energia.")
        self.assertIn("A fotossintese converte luz em energia.", prompt)

    def test_sem_chave(self):
        # Simula ambiente sem GEMINI_API_KEY
        with patch.dict(os.environ, {"GEMINI_API_KEY": ""}, clear=False):
            with self.assertRaises(ConfiguracaoError):
                carregar_configuracao()

    def test_temp_invalida(self):
        # Simula temperatura fora do formato numérico
        env_fake = {"GEMINI_API_KEY": "chave-teste", "GEMINI_TEMPERATURE": "abc"}
        with patch.dict(os.environ, env_fake, clear=False):
            with self.assertRaises(ConfiguracaoError):
                carregar_configuracao()

    @patch("src.llm_service.genai.Client")
    def test_resumo_mock(self, mock_client_cls):
        # Simula a resposta do SDK sem fazer requisição externa à API
        mock_response = MagicMock()
        mock_response.text = "- Topico simulado 1\n- Topico simulado 2"
        mock_client_cls.return_value.models.generate_content.return_value = mock_response

        config = AppConfig(
            api_key="chave-falsa-teste",
            model_name="gemini-3.5-flash-lite",
            max_output_tokens=300,
            temperature=0.2,
        )
        resumo = gerar_resumo("Texto de teste local.", config)

        self.assertEqual(resumo, "- Topico simulado 1\n- Topico simulado 2")
        mock_client_cls.return_value.models.generate_content.assert_called_once()


if __name__ == "__main__":
    unittest.main()