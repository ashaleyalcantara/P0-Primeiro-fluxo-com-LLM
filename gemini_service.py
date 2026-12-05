
from google.genai.errors import APIError, ClientError, ServerError
import httpx2


class GeminiServiceError(Exception):
    """Representa erros tratados durante a comunicação com o Gemini."""


def call_gemini(client, prompt, settings):
    """Envia a solicitação ao Gemini com configurações personalizadas."""

    try:
        interaction = client.interactions.create(
            model=settings["model"],
            input=prompt,
            generation_config={
                "max_output_tokens": settings["max_output_tokens"],
                "temperature": settings["temperature"]
            }
        )

        return interaction

    except httpx2.TimeoutException:
        raise GeminiServiceError(
            "A solicitação demorou demais. Tente novamente."
        ) from None

    except httpx2.ConnectError:
        raise GeminiServiceError(
            "Não foi possível conectar ao Gemini. Verifique sua conexão."
        ) from None

    except ClientError as error:
        error_message = str(error).lower()

        if error.code in (401, 403) or (
            "api key" in error_message
            and ("not valid" in error_message or "invalid" in error_message)
        ):
            raise GeminiServiceError(
                "A credencial do Gemini é inválida. Verifique sua configuração."
            ) from None

        raise GeminiServiceError(
            "O Gemini rejeitou a solicitação. Verifique a configuração e tente novamente."
        ) from None

    except ServerError:
        raise GeminiServiceError(
            "O serviço Gemini está temporariamente indisponível. Tente novamente mais tarde."
        ) from None

    except APIError:
        raise GeminiServiceError(
            "Ocorreu um erro ao processar sua solicitação no Gemini."
        ) from None

    except Exception as error:
        if type(error).__name__ == "AuthenticationError":
            raise GeminiServiceError(
                "A credencial do Gemini é inválida. Verifique sua configuração."
            ) from None

        raise


def process_response(interaction):
    """Verifica e recupera o texto retornado pelo modelo."""

    response_text = getattr(interaction, "output_text", None)

    if not isinstance(response_text, str):
        raise ValueError(
            "O modelo retornou uma resposta em formato inesperado."
        )

    if not response_text.strip():
        raise ValueError("O modelo retornou uma resposta vazia.")

    return response_text.strip()
