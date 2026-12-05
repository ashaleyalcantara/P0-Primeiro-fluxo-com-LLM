
import unittest
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout

from gemini_service import GeminiServiceError
from main import main


class TestMain(unittest.TestCase):

    def setUp(self):
        self.client = "cliente"

        self.settings = {
            "model": "gemini-3.5-flash-lite",
            "max_output_tokens": 2048,
            "temperature": 0.2
        }

        self.configuration = (self.client, self.settings)

    def test_empty_input(self):
        with patch("main.get_user_input", return_value=None):
            with patch("main.load_configuration") as mock_config:
                output = StringIO()

                with redirect_stdout(output):
                    main()

                mock_config.assert_not_called()

    def test_successful_execution(self):
        with patch("main.get_user_input", return_value="O aluno estudou."):
            with patch(
                "main.load_configuration",
                return_value=self.configuration
            ):
                with patch("main.build_prompt", return_value="prompt"):
                    with patch(
                        "main.call_gemini",
                        return_value="interacao"
                    ) as mock_call:
                        with patch(
                            "main.process_response",
                            return_value="Análise sintática concluída."
                        ):
                            output = StringIO()

                            with redirect_stdout(output):
                                main()

                            mock_call.assert_called_once_with(
                                self.client,
                                "prompt",
                                self.settings
                            )

        self.assertIn("ANÁLISE SINTÁTICA", output.getvalue())
        self.assertIn("O aluno estudou.", output.getvalue())
        self.assertIn(
            "Análise sintática concluída.",
            output.getvalue()
        )

    def test_missing_api_key(self):
        with patch("main.get_user_input", return_value="O aluno estudou."):
            with patch("main.load_configuration") as mock_config:
                mock_config.side_effect = ValueError(
                    "Chave de API não encontrada. Verifique o arquivo .env."
                )

                output = StringIO()

                with redirect_stdout(output):
                    main()

        self.assertIn(
            "Erro de configuração ou resposta:",
            output.getvalue()
        )
        self.assertNotIn("Traceback", output.getvalue())

    def test_gemini_service_error(self):
        with patch("main.get_user_input", return_value="O aluno estudou."):
            with patch(
                "main.load_configuration",
                return_value=self.configuration
            ):
                with patch("main.build_prompt", return_value="prompt"):
                    with patch("main.call_gemini") as mock_call:
                        mock_call.side_effect = GeminiServiceError(
                            "A solicitação demorou demais. Tente novamente."
                        )

                        output = StringIO()

                        with redirect_stdout(output):
                            main()

        self.assertIn(
            "Erro na comunicação com o Gemini:",
            output.getvalue()
        )
        self.assertNotIn("Traceback", output.getvalue())

    def test_invalid_response(self):
        with patch("main.get_user_input", return_value="O aluno estudou."):
            with patch(
                "main.load_configuration",
                return_value=self.configuration
            ):
                with patch("main.build_prompt", return_value="prompt"):
                    with patch(
                        "main.call_gemini",
                        return_value="interacao"
                    ):
                        with patch(
                            "main.process_response",
                            side_effect=ValueError(
                                "O modelo retornou uma resposta vazia."
                            )
                        ):
                            output = StringIO()

                            with redirect_stdout(output):
                                main()

        self.assertIn(
            "Erro de configuração ou resposta:",
            output.getvalue()
        )
        self.assertNotIn("Traceback", output.getvalue())

    def test_unexpected_error(self):
        with patch("main.get_user_input", return_value="O aluno estudou."):
            with patch(
                "main.load_configuration",
                return_value=self.configuration
            ):
                with patch("main.build_prompt", return_value="prompt"):
                    with patch("main.call_gemini") as mock_call:
                        mock_call.side_effect = RuntimeError(
                            "Technical error"
                        )

                        output = StringIO()

                        with redirect_stdout(output):
                            main()

        self.assertIn(
            "Ocorreu um erro inesperado durante a análise.",
            output.getvalue()
        )
        self.assertNotIn("Technical error", output.getvalue())
        self.assertNotIn("Traceback", output.getvalue())


    def test_logs_do_not_include_user_input(self):
        frase = "Esta frase nao deve aparecer nos logs."

        with patch("builtins.input", return_value=frase):
            with patch(
                "main.load_configuration",
                return_value=self.configuration
            ):
                with patch("main.build_prompt", return_value="prompt"):
                    with patch(
                        "main.call_gemini",
                        return_value="interacao"
                    ):
                        with patch(
                            "main.process_response",
                            return_value="Analise concluida."
                        ):
                            with self.assertLogs(
                                "main",
                                level="INFO"
                            ) as captured:
                                main()

        registros = "\n".join(captured.output)

        self.assertIn("Aplicação iniciada.", registros)
        self.assertIn("Entrada recebida para análise.", registros)
        self.assertIn("Análise concluída com sucesso.", registros)
        self.assertNotIn(frase, registros)


if __name__ == "__main__":
    unittest.main()
