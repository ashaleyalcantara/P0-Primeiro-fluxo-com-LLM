
import os
import unittest
from unittest.mock import patch, Mock

from config import load_configuration


class TestLoadConfiguration(unittest.TestCase):

    @patch.dict("os.environ", {}, clear=True)
    @patch("config.load_dotenv")
    def test_missing_api_key(self, mock_load_dotenv):
        with self.assertRaises(ValueError) as context:
            load_configuration()

        self.assertEqual(
            str(context.exception),
            "Chave de API não encontrada. Verifique o arquivo .env."
        )

    @patch("config.genai.Client")
    @patch("config.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-key"
    }, clear=True)
    def test_default_settings(
        self,
        mock_load_dotenv,
        mock_client
    ):
        client = Mock()
        mock_client.return_value = client

        result_client, settings = load_configuration()

        self.assertIs(result_client, client)
        self.assertEqual(settings["model"], "gemini-3.5-flash-lite")
        self.assertEqual(settings["max_output_tokens"], 2048)
        self.assertEqual(settings["temperature"], 0.2)

    @patch("config.genai.Client")
    @patch("config.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-key",
        "GEMINI_MODEL": "modelo-personalizado",
        "GEMINI_MAX_OUTPUT_TOKENS": "1024",
        "GEMINI_TEMPERATURE": "0.7"
    }, clear=True)
    def test_custom_settings(
        self,
        mock_load_dotenv,
        mock_client
    ):
        _, settings = load_configuration()

        self.assertEqual(settings["model"], "modelo-personalizado")
        self.assertEqual(settings["max_output_tokens"], 1024)
        self.assertEqual(settings["temperature"], 0.7)

    @patch("config.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-key",
        "GEMINI_MAX_OUTPUT_TOKENS": "abc"
    }, clear=True)
    def test_invalid_max_output_tokens(self, mock_load_dotenv):
        with self.assertRaises(ValueError):
            load_configuration()

    @patch("config.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-key",
        "GEMINI_TEMPERATURE": "abc"
    }, clear=True)
    def test_invalid_temperature(self, mock_load_dotenv):
        with self.assertRaises(ValueError):
            load_configuration()

    @patch("config.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-key",
        "GEMINI_TEMPERATURE": "3"
    }, clear=True)
    def test_temperature_out_of_range(self, mock_load_dotenv):
        with self.assertRaises(ValueError):
            load_configuration()


if __name__ == "__main__":
    unittest.main()
