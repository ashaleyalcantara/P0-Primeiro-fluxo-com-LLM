# Analisador Sintático de Frases em Português

Projeto desenvolvido como parte do **P0 — Primeiro Fluxo com LLM**, com o objetivo de explorar a integração entre Python e Modelos de Linguagem de Grande Porte (LLMs).

## Sobre o projeto

O Analisador Sintático de Frases em Português é uma aplicação executada pelo terminal que utiliza a API do Google Gemini para realizar análises sintáticas de frases fornecidas pelo usuário.

A aplicação recebe uma frase em língua portuguesa, envia uma solicitação ao modelo de linguagem e apresenta os elementos sintáticos identificados, acompanhados de explicações sobre suas funções na oração.

## Problema e público-alvo

Estudantes que estão aprendendo sintaxe da língua portuguesa podem apresentar dificuldades para identificar os elementos que constituem uma oração e compreender as relações entre eles.

O projeto busca auxiliar estudantes nesse processo, oferecendo uma análise sintática acompanhada de explicações sobre a estrutura das frases.

**Problema escolhido:** auxiliar na identificação e compreensão dos elementos sintáticos de frases em língua portuguesa por meio de uma análise automatizada.

**Público-alvo:** estudantes que desejam compreender melhor a estrutura sintática das orações.

## Justificativa para utilização de um LLM

A análise sintática envolve interpretação de linguagem natural, identificação de relações entre palavras e compreensão do contexto da oração.

Diferentemente de uma classificação baseada apenas em regras fixas, um modelo de linguagem pode interpretar diferentes construções linguísticas e produzir explicações contextualizadas sobre os elementos identificados.

Por esse motivo, foi escolhido um Modelo de Linguagem de Grande Porte para realizar a análise das frases e apresentar os resultados em linguagem natural.

## Funcionamento da solução

A aplicação funciona por meio de uma interface de terminal e realiza as seguintes etapas:

1. Recebe uma frase em língua portuguesa.
2. Verifica se a entrada foi preenchida.
3. Carrega as configurações de acesso ao Google Gemini.
4. Prepara as instruções para a análise sintática.
5. Envia a solicitação ao modelo de linguagem.
6. Processa a resposta recebida.
7. Apresenta os elementos sintáticos e uma explicação aprofundada ao usuário.

A aplicação identifica os seguintes elementos:

- Sujeito;
- Núcleo do sujeito;
- Predicado;
- Núcleo do predicado;
- Verbo;
- Objeto direto;
- Objeto indireto;
- Adjunto adverbial e seu tipo, quando identificado.

## Tecnologias utilizadas

- **Python 3.14.0:** linguagem de programação utilizada no desenvolvimento.
- **Google Gemini API:** serviço utilizado para realizar a análise sintática.
- **gemini-3.5-flash-lite:** modelo de linguagem utilizado.
- **google-genai 3.5.0:** SDK para integração com a API do Gemini.
- **python-dotenv 1.2.4:** biblioteca utilizada para carregar variáveis de ambiente.
- **httpx2 2.16.2:** biblioteca utilizada no tratamento de exceções de comunicação e timeout.
- **unittest:** framework utilizado nos testes automatizados.
- **unittest.mock:** recursos utilizados para simular comportamentos e respostas do serviço.

As dependências estão registradas no arquivo `requirements.txt`.

## Estrutura do projeto

```text
P0-Primeiro-fluxo-com-LLM/
│
├── tests/
│   ├── test_config.py
│   ├── test_gemini_service.py
│   ├── test_main.py
│   └── test_validation.py
│
├── .env.example
├── .gitignore
├── config.py
├── gemini_service.py
├── main.py
├── prompt.py
├── README.md
└── requirements.txt
```

As responsabilidades estão organizadas da seguinte maneira:

- **main.py:** coordena a execução, captura a entrada e apresenta o resultado.
- **config.py:** carrega as configurações e inicializa o cliente Gemini.
- **prompt.py:** prepara as instruções enviadas ao modelo.
- **gemini_service.py:** realiza a chamada ao Gemini, processa a resposta e trata os erros relacionados ao serviço.
- **tests/:** contém os testes automatizados das funcionalidades e dos cenários de erro.

O arquivo `.env` é criado localmente pelo usuário e não deve ser enviado ao repositório. As pastas `.venv/` e `__pycache__/` também são arquivos locais ignorados pelo Git.

## Limites do projeto

O projeto mantém o escopo de uma aplicação Python executada localmente, com entrada e saída textual e integração com um único modelo de linguagem.

Não fazem parte do escopo:

- Interface gráfica ou aplicação web;
- Aplicativo móvel;
- Banco de dados;
- Autenticação de usuários;
- Integração com múltiplos modelos;
- RAG ou agentes autônomos;
- Treinamento ou ajuste de modelos;
- Implantação em nuvem.

A aplicação tem finalidade acadêmica e experimental, não substituindo materiais didáticos ou a avaliação de um professor.

## Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3.14.0;
- Git;
- Uma chave de API do Google Gemini.

Também é necessário possuir acesso à internet para realizar as solicitações ao modelo.

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/ashaleyalcantara/P0-Primeiro-fluxo-com-LLM.git
```

### 2. Acessar a pasta do projeto

```bash
cd P0-Primeiro-fluxo-com-LLM
```

### 3. Criar o ambiente virtual

No Windows, utilizando PowerShell:

```powershell
py -3.14 -m venv .venv
```

### 4. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

## Configuração de acesso ao Gemini

A aplicação utiliza a API do Google Gemini e necessita de uma chave de API para realizar as solicitações.

### 1. Obter uma chave de API

A chave pode ser obtida por meio do Google AI Studio:

https://aistudio.google.com/apikey

### 2. Criar o arquivo .env

Na raiz do projeto, crie um arquivo chamado `.env`, utilizando o `.env.example` como referência.

Adicione a variável de ambiente:

```env
GEMINI_API_KEY=sua_chave_de_api
```

Substitua `sua_chave_de_api` pela chave obtida no serviço.

O arquivo `.env` contém informações privadas e não deve ser compartilhado ou enviado ao GitHub.

O arquivo `.env.example` deve permanecer no repositório, sem conter credenciais reais.

O `.gitignore` é utilizado para impedir que arquivos locais e informações sensíveis sejam incluídos no versionamento.

## Execução

Com o ambiente virtual ativado, as dependências instaladas e a chave de API configurada, execute:

```powershell
python main.py
```

O programa solicitará uma frase para análise sintática.

## Exemplo de entrada e saída

**Entrada:**

```text
Digite uma frase para análise sintática: O aluno estudou bastante para a prova.
```

**Exemplo de saída:**

```text
ANÁLISE SINTÁTICA

Frase analisada: O aluno estudou bastante para a prova.

- Sujeito: O aluno
- Núcleo do sujeito: aluno
- Predicado: estudou bastante para a prova
- Núcleo do predicado: estudou
- Verbo: estudou
- Objeto direto: Não identificado
- Objeto indireto: Não identificado
- Adjunto adverbial: bastante (tipo: intensidade)
  e para a prova (tipo: finalidade)
```

Após a identificação dos elementos sintáticos, a aplicação apresenta uma explicação aprofundada sobre a estrutura da oração.

A resposta apresentada é produzida pelo modelo e pode variar conforme a interpretação da frase.

## Tratamento de erros

A aplicação possui tratamentos para situações previsíveis, evitando que erros técnicos sejam apresentados diretamente ao usuário.

Entre os cenários tratados estão:

- Entrada vazia;
- Ausência da chave de API;
- Credencial inválida;
- Falha de conexão;
- Timeout na solicitação;
- Indisponibilidade do serviço;
- Resposta vazia;
- Resposta em formato inesperado.

Quando ocorre uma entrada vazia, a aplicação impede o envio da solicitação ao Gemini e apresenta uma orientação ao usuário.

Nos casos de falha de comunicação, configuração ou resposta, são apresentadas mensagens compreensíveis, sem exibir rastreamentos técnicos extensos.

## Testes e validação

O projeto utiliza `unittest` e `unittest.mock` para verificar o funcionamento da aplicação e o tratamento de situações de sucesso e falha.

### Testes simulados

Os testes automatizados simulam comportamentos do serviço Gemini, permitindo verificar o tratamento de diferentes situações sem realizar chamadas reais à API.

São contemplados os seguintes cenários:

- Ausência da chave de API;
- Credencial inválida;
- Erro de autenticação;
- Falha de conexão;
- Timeout;
- Indisponibilidade do serviço;
- Erros genéricos da API;
- Resposta vazia;
- Resposta contendo apenas espaços;
- Resposta em formato inesperado;
- Validação de entrada;
- Execução bem-sucedida e tratamento de erros na aplicação.

Esses testes utilizam objetos simulados e não dependem de uma conexão real com o Gemini.

### Testes reais

Além dos testes automatizados, foram realizadas execuções manuais utilizando a API do Google Gemini.

Foram verificados os seguintes cenários:

- **Entrada simples:** análise da frase "O aluno estudou bastante para a prova.", verificando a identificação dos elementos sintáticos.
- **Entrada com acentuação e termos coordenados:** análise da frase "A menina comprou pão, café e açúcar.", verificando o processamento de caracteres especiais e a identificação dos objetos coordenados.
- **Entrada complexa:** análise da frase "Embora estivesse cansado, o estudante terminou o trabalho porque precisava entregá-lo no dia seguinte.", verificando a interpretação de orações subordinadas adverbiais concessivas e causais.
- **Entrada vazia:** verificação de que a aplicação impede o envio de uma solicitação sem conteúdo.
- **Credencial inválida:** utilização temporária de uma chave inválida para verificar se a aplicação identifica o erro de autenticação e apresenta uma mensagem específica ao usuário.

Os testes com credenciais inválidas foram realizados sem expor ou compartilhar a chave utilizada.

### Executar os testes automatizados

Com o ambiente virtual ativado, execute:

```powershell
python -m unittest discover -s tests -v
```

Na versão intermediária, foram executados 19 testes automatizados, todos aprovados.

Os testes simulados verificam a lógica local e o tratamento de erros sem consumir solicitações da API do Gemini.

## Limitações conhecidas

- A qualidade da análise depende da interpretação realizada pelo modelo de linguagem.
- Os resultados podem variar entre solicitações.
- A aplicação depende de conexão com a internet e da disponibilidade da API do Google Gemini.
- A análise produzida pelo modelo pode apresentar classificações incorretas ou imprecisões na identificação das relações sintáticas, especialmente em períodos compostos. Por isso, recomenda-se conferir os resultados em contextos acadêmicos.

## Vídeo de demonstração

**Vídeo:** a ser disponibilizado após a conclusão do projeto.

O vídeo será publicado no YouTube como não listado e apresentará o problema escolhido, o funcionamento da aplicação, uma execução real, um cenário de falha, decisões técnicas e uma reflexão sobre o desenvolvimento.

## Autoria

Desenvolvido por **Ashaley de Oliveira Alcantara**.

Projeto acadêmico e experimental desenvolvido durante o Programa de Capacitação em Agentes de Inteligência Artificial.