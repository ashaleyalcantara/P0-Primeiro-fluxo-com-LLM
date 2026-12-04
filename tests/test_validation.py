
import unittest
from unittest.mock import patch

from main import get_user_input


class TestGetUserInput(unittest.TestCase):

    @patch("builtins.input", return_value="O aluno estudou bastante.")
    def test_valid_input(self, mock_input):
        result = get_user_input()

        self.assertEqual(result, "O aluno estudou bastante.")

    @patch("builtins.input", return_value="")
    @patch("builtins.print")
    def test_empty_input(self, mock_print, mock_input):
        result = get_user_input()

        self.assertIsNone(result)

        mock_print.assert_called_once_with(
            "A frase não pode estar vazia. Digite uma frase para continuar."
        )


if __name__ == "__main__":
    unittest.main()
