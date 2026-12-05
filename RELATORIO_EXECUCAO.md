# RELATORIO_EXECUCAO

## 1. Evolução por nível

### O que foi construído no Básico

No nível Básico, foi desenvolvida a primeira versão funcional do
projeto, estabelecendo a comunicação com a API do Google Gemini e o
processamento da resposta gerada pelo modelo a partir de uma frase
fornecida pelo usuário.

Essa versão era composta pelos seguintes arquivos:

-   **main.py:** responsável por capturar a entrada digitada pelo
    usuário, preparar a solicitação com as instruções de análise
    sintática, realizar a comunicação com a API do Gemini e apresentar a
    resposta obtida.
-   **.env.example:** apresentava o modelo de declaração da variável
    utilizada para armazenar a chave de acesso à API no arquivo `.env`.
-   **requirements.txt:** armazenava as dependências necessárias para o
    funcionamento do projeto.
-   **.gitignore:** definia os arquivos e diretórios que não deveriam
    ser enviados ao repositório, como o `.env`, por conter credenciais,
    e o `.venv`, correspondente ao ambiente virtual de desenvolvimento.
-   **README.md:** apresentava o contexto geral do projeto e as
    instruções iniciais para sua execução, embora ainda precisasse de
    complementações para documentar os requisitos e as funcionalidades
    desenvolvidas nas etapas seguintes.

### O que foi acrescentado no Intermediário

No nível Intermediário, o foco inicial foi separar as responsabilidades
que, no nível Básico, estavam concentradas no arquivo `main.py`. Para
isso, o código foi modularizado e distribuído entre os seguintes
arquivos:

-   **gemini_service.py:** responsável por realizar a comunicação com a
    API do Google Gemini, processar a resposta recebida e tratar os
    erros relacionados à comunicação com o serviço.
-   **prompt.py:** responsável por armazenar e organizar o prompt
    enviado à inteligência artificial, contendo as instruções para a
    realização da análise sintática.
-   **config.py:** responsável por carregar as configurações necessárias
    para a aplicação, incluindo a chave de acesso à API e a
    inicialização do cliente Gemini.
-   **main.py:** teve suas responsabilidades reduzidas, passando a
    receber e validar a entrada do usuário, coordenar as operações entre
    os módulos e organizar a apresentação do resultado.

Após o processo de modularização, a prioridade passou a ser a
implementação dos testes automatizados solicitados na atividade. Para
isso, foi criada a pasta `tests`, destinada a reunir os arquivos
responsáveis por verificar o funcionamento dos diferentes módulos da
aplicação:

-   **test_config.py:** reúne os testes relacionados ao carregamento e à
    validação das configurações da aplicação, como a ausência da chave
    de API e a inicialização do cliente.
-   **test_gemini_service.py:** verifica as operações relacionadas ao
    Gemini, incluindo o processamento das respostas e o tratamento de
    diferentes situações de erro.
-   **test_main.py:** verifica o comportamento da função principal e das
    operações de entrada e saída, incluindo a rejeição de entradas
    vazias e o tratamento de falhas durante a execução.
-   **test_validation.py:** reúne testes voltados à validação das
    entradas e das respostas, verificando se situações inválidas são
    identificadas corretamente.

Os testes passaram a verificar partes específicas da aplicação,
facilitando a identificação de problemas e reduzindo a necessidade de
verificações manuais a cada alteração. Os testes e as instruções para
executá-los também passaram a ser documentados no README.

### O que foi acrescentado no Avançado

No nível Avançado, foi realizado o refinamento do projeto, com o
objetivo de permitir que o usuário personalize as configurações
utilizadas pelo modelo de inteligência artificial sem precisar modificar
o código-fonte da aplicação.

Para isso, foram realizadas alterações principalmente nos arquivos
`config.py` e `gemini_service.py`, permitindo configurar parâmetros como
o modelo Gemini utilizado, o limite máximo de tokens da resposta e a
temperatura de geração. Essas mudanças também exigiram adaptações nos
testes automatizados, para que continuassem verificando corretamente o
funcionamento da aplicação.

Também foi desenvolvido um sistema de registros de execução (*logs*),
com a criação do arquivo `logging_config.py`, responsável por configurar
o registro de eventos da aplicação e criar automaticamente a pasta
`logs` e o arquivo `app.log`, onde essas informações são armazenadas. A
pasta `logs` foi adicionada ao `.gitignore`, evitando que os arquivos
gerados durante a execução fossem enviados ao repositório. Os registros
foram configurados para não armazenar as frases digitadas, os prompts,
as respostas ou as credenciais.

Por fim, foi criado um segundo ambiente virtual de desenvolvimento,
denominado `.venv-teste`, separado do ambiente utilizado durante a
implementação. Esse ambiente foi utilizado para verificar se as
dependências poderiam ser instaladas a partir do `requirements.txt`, se
os testes automatizados seriam executados corretamente e se a aplicação
conseguiria realizar uma análise utilizando a API real do Google Gemini.

A validação foi concluída com sucesso: os 26 testes automatizados foram
aprovados e a aplicação realizou uma análise sintática no novo ambiente.
Durante a primeira tentativa de comunicação com o Gemini, ocorreu uma
resposta HTTP 503 (*Service Unavailable*), mas uma nova tentativa foi
bem-sucedida, retornando HTTP 200 (*OK*).

Além disso, a documentação do README foi ampliada para apresentar as
novas configurações disponíveis, o funcionamento dos logs, as instruções
de instalação, as versões das principais dependências e os resultados da
validação em ambiente limpo.

## 2. Decisões principais

### 1. Escolha do modelo Gemini

-   **Decisão tomada:** utilizar o modelo `gemini-3.5-flash-lite` para
    realizar as análises sintáticas.
-   **Alternativa considerada:** inicialmente, foi testado o modelo
    `gemini-3.6-flash`, mas ele apresentou erros HTTP 503, indicando
    indisponibilidade temporária do serviço.
-   **Justificativa:** optamos pelo `gemini-3.5-flash-lite` por ser uma
    alternativa mais leve, que não exigia a habilitação de faturamento e
    apresentou funcionamento adequado durante os testes iniciais.

### 2. Modularização do código utilizando funções

-   **Decisão tomada:** dividir as responsabilidades inicialmente
    concentradas no `main.py` em diferentes arquivos, utilizando funções
    para organizar as operações da aplicação.
-   **Alternativa considerada:** manter toda a implementação em um único
    arquivo ou adotar uma estrutura baseada em classes e programação
    orientada a objetos.
-   **Justificativa:** a separação em módulos permitiu organizar melhor
    o código, atribuindo responsabilidades específicas a cada arquivo,
    como configuração, preparação do prompt e comunicação com o Gemini.
    A utilização de funções manteve a implementação simples e adequada à
    dimensão do projeto, facilitando a manutenção e a criação de testes
    automatizados.

### 3. Armazenamento da chave de API em variável de ambiente

-   **Decisão tomada:** armazenar a chave de acesso à API em uma
    variável de ambiente, utilizando o arquivo `.env`.
-   **Alternativa considerada:** inserir diretamente a chave de API no
    código-fonte.
-   **Justificativa:** essa escolha evita expor credenciais no código e
    no repositório, além de facilitar a configuração do projeto em
    diferentes ambientes.

## 3. Testes e resultados

  ---------------------------------------------------------------------------
  Teste             Entrada ou situação Resultado esperado  Resultado obtido
  ----------------- ------------------- ------------------- -----------------
  Análise sintática Frase válida em     Retorno de uma      **Sucesso:** o
  com a API real    português           análise sintática   Gemini retornou a
                                                            análise
                                                            solicitada.

  Entrada vazia     Usuário envia       Impedir o envio da  **Sucesso:** a
                    apenas espaços ou   solicitação ao      entrada é
                    não informa uma     modelo              rejeitada e a
                    frase                                   execução é
                                                            encerrada sem
                                                            chamar a API.

  Configuração sem  Variável            Informar que a      **Sucesso:** a
  chave             `GEMINI_API_KEY`    chave não foi       ausência da chave
                    ausente             configurada         é identificada e
                                                            tratada.

  Configurações     Limite de tokens ou Impedir o uso de    **Sucesso:** os
  inválidas         temperatura com     parâmetros          valores são
                    valor inválido      incorretos          validados e
                                                            mensagens de erro
                                                            são apresentadas.

  Falha na          Erros de            Tratar a falha sem  **Sucesso:** os
  comunicação       autenticação,       interromper a       erros previstos
                    conexão, tempo      aplicação com erro  são convertidos
                    limite ou           não tratado         em mensagens
                    indisponibilidade                       compreensíveis.
                    do serviço                              

  Resposta inválida Modelo retorna      Identificar que a   **Sucesso:** a
  ou vazia          conteúdo ausente,   resposta não pode   resposta é
                    inesperado ou vazio ser utilizada       validada e a
                                                            situação é
                                                            tratada.

  Proteção dos logs Execução com uma    Registrar eventos   **Sucesso:** o
                    frase de teste      sem armazenar o     teste verificou
                                        conteúdo digitado   que a entrada do
                                                            usuário não foi
                                                            incluída nos
                                                            logs.

  Comunicação       Primeira tentativa  Identificar a       **Falha
  inicial           de execução no      indisponibilidade e inicial:** a
  indisponível      ambiente de teste,  permitir nova       primeira chamada
                    com retorno HTTP    tentativa           não foi
                    503                                     concluída; uma
                                                            nova tentativa
                                                            retornou HTTP 200
                                                            e a análise foi
                                                            realizada.
  ---------------------------------------------------------------------------

Ao final da etapa Avançada, foram executados **26 testes
automatizados**, todos aprovados. Também foi realizada uma execução
manual utilizando a API real do Gemini no ambiente virtual independente.

## 4. Falhas e limitações

Durante os testes de comunicação com o Google Gemini, ocorreram
respostas HTTP 503 (*Service Unavailable*), indicando indisponibilidade
temporária do serviço. A situação foi identificada pelas mensagens
exibidas durante a execução. Em um dos testes de validação do ambiente
independente, a primeira tentativa falhou, mas uma nova tentativa foi
concluída com sucesso, retornando HTTP 200.

Essa ocorrência não foi corrigida diretamente no projeto, pois estava
relacionada à disponibilidade externa da API, e não a um erro na
implementação. A aplicação passou a tratar esse tipo de falha e informar
o usuário, mas ainda depende da disponibilidade do serviço do Google
para realizar as análises.

Outra limitação é que a análise sintática é gerada por um modelo de
linguagem. Portanto, mesmo com um prompt estruturado e configurações
definidas, podem ocorrer interpretações incorretas ou respostas
incompletas. Os resultados precisam ser conferidos, especialmente em
frases mais complexas.

## 5. Uso de IA no desenvolvimento

Durante o desenvolvimento do projeto, foi utilizado o ChatGPT, na versão
GPT-6, como ferramenta de apoio à implementação, à organização do
código, à elaboração de testes automatizados, ao tratamento de erros e à
construção da documentação. A ferramenta auxiliou na identificação de
problemas, na escolha de soluções e na explicação de conceitos e
comandos utilizados ao longo das etapas.

As sugestões fornecidas foram analisadas e, quando necessário, adaptadas
às necessidades do projeto. Além disso, foram realizadas modificações e
tomadas decisões por iniciativa própria, incluindo ajustes no código, na
organização dos arquivos, nos testes, no prompt, na formatação da saída
exibida ao usuário e na documentação. A IA também foi utilizada como
apoio na interpretação de erros e no aprimoramento dos textos do README
e do relatório.

As soluções propostas foram verificadas por meio da execução da
aplicação, dos testes automatizados, de chamadas reais à API do Google
Gemini e da validação em um segundo ambiente virtual. Dessa forma, a IA
atuou como suporte ao desenvolvimento, enquanto as decisões finais, as
alterações e a verificação dos resultados ficaram sob responsabilidade
da desenvolvedora.

## 6. Reflexão final

O desenvolvimento do projeto permitiu compreender melhor como integrar
uma aplicação Python a uma API de inteligência artificial e como evoluir
uma solução inicial para uma estrutura modular, testável e configurável.
Também foi possível aprofundar conhecimentos sobre organização de
código, tratamento de erros, testes automatizados, variáveis de
ambiente, registros de execução e controle de dependências.

A competência mais desenvolvida foi a capacidade de implementar e
aprimorar uma aplicação de forma incremental, identificando problemas,
avaliando alternativas e verificando as soluções por meio de testes.

Como aspecto a aprimorar, destaco a necessidade de aprofundar os
conhecimentos sobre testes, arquitetura de software e avaliação da
qualidade das respostas produzidas por modelos de linguagem, buscando
desenvolver aplicações cada vez mais confiáveis e robustas.
