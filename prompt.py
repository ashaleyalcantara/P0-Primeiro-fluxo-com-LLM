
def build_prompt(frase):
    """Prepara as instruções para a análise sintática."""

    return f"""
Realize a análise sintática da seguinte frase em língua portuguesa:

<frase>
{frase}
</frase>

Identifique os seguintes elementos:
- Sujeito;
- Núcleo do sujeito;
- Predicado;
- Núcleo do predicado;
- Verbo;
- Objeto direto;
- Objeto indireto;
- Adjunto adverbial e seu tipo, quando identificado.

Organize os resultados em formato de lista, apresentando
cada elemento sintático em uma linha, seguido de sua identificação.

Quando um elemento não for identificado, informe
"Não identificado".

Considere exatamente a frase fornecida, mesmo que apresente
desvios gramaticais. Não solicite outra frase nem invente
elementos que não estejam presentes.

Após a lista, apresente uma explicação mais aprofundada,
abordando:
- A classificação do sujeito e a função de seu núcleo;
- A classificação do predicado e seu núcleo;
- A classificação do verbo quanto à transitividade;
- A relação entre o verbo e seus complementos;
- A função dos adjuntos adverbiais identificados.

Explique como os elementos se relacionam dentro da oração,
utilizando a própria frase como exemplo.

Apresente explicações claras, organizadas e tecnicamente
consistentes, sem mencionar hipóteses descartadas.

Retorne a resposta em texto simples, sem utilizar JSON ou tabelas.
"""
