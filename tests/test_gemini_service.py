
import unittest
from unittest.mock import Mock

import httpx2
from google.genai.errors import APIError, ClientError, ServerError

from gemini_service import (
    GeminiServiceError,
    call_gemini,
    process_response
)


class TestProcessResponse(unittest.TestCase):

    def test_empty_response(self):
        interaction = Mock()
        interaction.output_text = ""

        with self.assertRaises(ValueError) as context:
            process_response(interaction)

        self.assertEqual(
            str(context.exception),
            "O modelo retornou uma resposta vazia."
        )

    def test_response_with_only_spaces(self):
        interaction = Mock()
        interaction.output_text = "   "

        with self.assertRaises(ValueError):
            process_response(interaction)

    def test_valid_response(self):
        interaction = Mock()
        interaction.output_text = "  Análise sintática concluída.  "

        result = process_response(interaction)

        self.assertEqual(result, "Análise sintática concluída.")

    def test_unexpected_response_format(self):
        interaction = object()

        with self.assertRaises(ValueError) as context:
            process_response(interaction)

        self.assertEqual(
            str(context.exception),
            "O modelo retornou uma resposta em formato inesperado."
        )


class TestCallGemini(unittest.TestCase):

    def setUp(self):
        self.client = Mock()

        self.settings = {
            "model": "gemini-3.5-flash-lite",
            "max_output_tokens": 2048,
            "temperature": 0.2
        }

    def test_successful_call(self):
        interaction = Mock()
        self.client.interactions.create.return_value = interaction

        result = call_gemini(
            self.client,
            "prompt de teste",
            self.settings
        )

        self.assertIs(result, interaction)

        self.client.interactions.create.assert_called_once_with(
            model="gemini-3.5-flash-lite",
            input="prompt de teste",
            generation_config={
                "max_output_tokens": 2048,
                "temperature": 0.2
            }
        )

    def test_timeout(self):
        self.client.interactions.create.side_effect = (
            httpx2.TimeoutException("timeout")
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "A solicitação demorou demais. Tente novamente."
        )

    def test_connection_error(self):
        self.client.interactions.create.side_effect = (
            httpx2.ConnectError("connection error")
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "Não foi possível conectar ao Gemini. Verifique sua conexão."
        )

    def test_server_error(self):
        self.client.interactions.create.side_effect = ServerError(
            500,
            {"message": "Internal server error"}
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "O serviço Gemini está temporariamente indisponível. Tente novamente mais tarde."
        )

    def test_invalid_api_key(self):
        self.client.interactions.create.side_effect = ClientError(
            401,
            {"message": "API key not valid"}
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "A credencial do Gemini é inválida. Verifique sua configuração."
        )

    def test_generic_api_error(self):
        self.client.interactions.create.side_effect = APIError(
            400,
            {"message": "Bad request"}
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "Ocorreu um erro ao processar sua solicitação no Gemini."
        )

    def test_authentication_error(self):
        AuthenticationError = type(
            "AuthenticationError",
            (Exception,),
            {}
        )

        self.client.interactions.create.side_effect = AuthenticationError(
            "Invalid API key"
        )

        with self.assertRaises(GeminiServiceError) as context:
            call_gemini(self.client, "prompt de teste", self.settings)

        self.assertEqual(
            str(context.exception),
            "A credencial do Gemini é inválida. Verifique sua configuração."
        )


if __name__ == "__main__":
    unittest.main()
