
import os

from dotenv import load_dotenv
from google import genai

def load_configuration():
    """Carrega as configurações e inicializa o cliente Gemini."""

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Chave de API não encontrada. Verifique o arquivo .env."
        )

    client = genai.Client(api_key=api_key)

    return client