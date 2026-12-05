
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

    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    ).strip()

    if not model:
        raise ValueError("O modelo Gemini não foi informado.")

    try:
        max_output_tokens = int(
            os.getenv("GEMINI_MAX_OUTPUT_TOKENS", "2048")
        )
    except ValueError:
        raise ValueError(
            "O limite máximo de tokens deve ser um número inteiro."
        ) from None

    if max_output_tokens <= 0:
        raise ValueError(
            "O limite máximo de tokens deve ser maior que zero."
        )

    try:
        temperature = float(
            os.getenv("GEMINI_TEMPERATURE", "0.2")
        )
    except ValueError:
        raise ValueError(
            "A temperatura deve ser um número válido."
        ) from None

    if not 0 <= temperature <= 2:
        raise ValueError(
            "A temperatura deve estar entre 0 e 2."
        )

    client = genai.Client(api_key=api_key)

    settings = {
        "model": model,
        "max_output_tokens": max_output_tokens,
        "temperature": temperature
    }

    return client, settings
