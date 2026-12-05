
import logging

from config import load_configuration
from prompt import build_prompt
from gemini_service import (
    GeminiServiceError,
    call_gemini,
    process_response
)
from logging_config import configure_logging


logger = logging.getLogger(__name__)


def get_user_input():
    """Recebe e valida a frase informada pelo usuário."""

    frase = input("Digite uma frase para análise sintática: ").strip()

    if not frase:
        logger.warning("Entrada vazia rejeitada.")
        print("A frase não pode estar vazia. Digite uma frase para continuar.")
        return None

    logger.info("Entrada recebida para análise.")
    return frase


def display_result(frase, resposta):
    """Apresenta o resultado da análise sintática."""

    print("\n              ANÁLISE SINTÁTICA")
    print(f"\nFrase analisada: {frase}")
    print("\n" + resposta)


def main():
    """Coordena a execução da aplicação."""

    logger.info("Aplicação iniciada.")

    frase = get_user_input()

    if frase is None:
        logger.info("Execução encerrada sem realizar análise.")
        return

    try:
        client, settings = load_configuration()
        logger.info("Configurações carregadas.")

        prompt = build_prompt(frase)

        logger.info("Enviando solicitação ao Gemini.")
        interaction = call_gemini(client, prompt, settings)

        logger.info("Resposta recebida do Gemini.")
        resposta = process_response(interaction)

        display_result(frase, resposta)

        logger.info("Análise concluída com sucesso.")

    except ValueError as error:
        logger.warning("Falha na configuração ou no processamento da resposta.")
        print(f"\nErro de configuração ou resposta: {error}")

    except GeminiServiceError as error:
        logger.error("Falha na comunicação com o Gemini.")
        print(f"\nErro na comunicação com o Gemini: {error}")

    except Exception:
        logger.exception("Ocorreu um erro inesperado durante a análise.")
        print(
            "\nOcorreu um erro inesperado durante a análise. "
            "Tente novamente."
        )


if __name__ == "__main__":
    configure_logging()
    main()
