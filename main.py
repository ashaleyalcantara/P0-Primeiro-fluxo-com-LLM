
from config import load_configuration
from prompt import build_prompt
from gemini_service import (
    GeminiServiceError,
    call_gemini,
    process_response
)


def get_user_input():
    """Recebe e valida a frase informada pelo usuário."""

    frase = input("Digite uma frase para análise sintática: ").strip()

    if not frase:
        print("A frase não pode estar vazia. Digite uma frase para continuar.")
        return None

    return frase


def display_result(frase, resposta):
    """Apresenta o resultado da análise sintática."""

    print("\n              ANÁLISE SINTÁTICA")
    print(f"\nFrase analisada: {frase}")
    print("\n" + resposta)


def main():
    """Coordena a execução da aplicação."""

    frase = get_user_input()

    if frase is None:
        return

    try:
        client = load_configuration()
        prompt = build_prompt(frase)
        interaction = call_gemini(client, prompt)
        resposta = process_response(interaction)

        display_result(frase, resposta)

    except ValueError as error:
        print(f"\nErro de configuração ou resposta: {error}")

    except GeminiServiceError as error:
        print(f"\nErro na comunicação com o Gemini: {error}")

    except Exception:
        print(
            "\nOcorreu um erro inesperado durante a análise. "
            "Tente novamente."
        )


if __name__ == "__main__":
    main()
