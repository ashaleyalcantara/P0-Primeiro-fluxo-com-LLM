
import unittest
from unittest.mock import patch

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




if __name__ == "__main__":
    unittest.main()
