# WebScraping Python + NodeJS

Projeto simples de web scraping que coleta colecoes de cursores do site `rw-designer.com`, salva os dados em `scraped.json` e exibe o resultado em uma interface web estatica servida por Node.js.

## Visao geral

O projeto e dividido em 3 partes:

- `main.py`: faz o scraping das paginas e gera ou atualiza o arquivo `scraped.json`
- `server.js`: sobe um servidor HTTP local para servir os arquivos estaticos
- `index.html` + `script.js` + `style.css`: interface que le o JSON e renderiza os cards dos cursores

## Estrutura do projeto

```text
.
|-- index.html
|-- main.py
|-- README.md
|-- requirements.txt
|-- scraped.json
|-- script.js
|-- server.js
`-- style.css
```

## Tecnologias usadas

- Python 3
- `requests`
- `beautifulsoup4`
- Node.js
- HTML, CSS e JavaScript puro

## Como funciona

1. O script Python acessa as paginas da biblioteca de cursores
2. Ele extrai titulo, imagem e link de cada colecao encontrada
3. Os dados novos sao combinados com o conteudo atual de `scraped.json`
4. A gravacao final remove duplicatas com base no campo `link`
5. O frontend faz `fetch("scraped.json")` e renderiza os cards no navegador

## Pre-requisitos

Antes de rodar, tenha instalado:

- Python 3
- Node.js

## Instalacao

Instale as dependencias Python com o arquivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Executando o projeto

### 1. Gerar ou atualizar os dados

```bash
python main.py
```

Esse comando:

- acessa as paginas configuradas no scraper
- trata falhas de requisicao por pagina
- atualiza `scraped.json` sem repetir itens ja existentes

### 2. Subir o servidor local

```bash
node server.js
```

O servidor ficara disponivel em:

```text
http://127.0.0.1:3000/
```

### 3. Abrir no navegador

Com o servidor rodando, abra a URL local para visualizar a galeria de cursores.

## Formato dos dados

O arquivo `scraped.json` segue esta estrutura:

```json
[
  {
    "titulo": "Yoda Lightsaber Cursors",
    "imagem": "https://www.rw-designer.com/cursor-teaser/yodalighsaber.png",
    "link": "https://www.rw-designer.com/cursor-set/yodalighsaber/"
  }
]
```

## Arquivos principais

### `main.py`

- centraliza configuracoes como URL base, timeout e paginas a percorrer
- carrega os dados existentes do JSON
- faz scraping com `requests` e `BeautifulSoup`
- remove duplicatas usando o link como chave unica
- salva o resultado final em UTF-8

### `server.js`

- cria um servidor HTTP nativo com o modulo `http`
- serve HTML, CSS, JS, JSON e imagens
- responde com content type correto para `.json`
- retorna erros `404` e `500` com mensagens mais claras

### `script.js`

- carrega `scraped.json` com `fetch`
- mostra estado de carregamento, sucesso, vazio e erro
- cria os cards dinamicamente
- adiciona `alt`, `loading="lazy"` e `rel="noopener noreferrer"`

### `index.html` e `style.css`

- usam estrutura semantica com `header`, `main` e `section`
- exibem mensagem de status para a interface
- aplicam layout responsivo em grid para os cards

## Melhorias aplicadas

- criado `requirements.txt` para instalacao de dependencias Python
- corrigida a estrutura do scraper para ficar mais clara e reutilizavel
- adicionado timeout nas requisicoes HTTP
- adicionado tratamento de erro por pagina no scraping
- removida a duplicacao de itens no `scraped.json`
- melhorado o servidor para servir `.json` corretamente
- melhoradas as mensagens de erro do backend e frontend
- adicionados feedback visual de carregamento e estado vazio na interface
- melhoradas semantica HTML, acessibilidade basica e responsividade da listagem

## Limitacoes atuais

- ainda nao existe `package.json` para padronizar scripts do Node.js
- o scraper depende da estrutura HTML atual do site de origem
- nao ha testes automatizados para validar scraping ou renderizacao

## Melhorias futuras sugeridas

- criar `package.json` com scripts como `start` e `scrape`
- adicionar logs mais detalhados ou modo verbose no scraper
- permitir configurar quantidade de paginas por argumento de linha de comando
- criar testes para o parser HTML e para o servidor local
- ordenar os resultados por titulo antes de salvar

## Objetivo do projeto

Este projeto e util como estudo pratico de:

- web scraping com Python
- consumo de JSON no frontend
- integracao simples entre automacao de dados e interface web
- servidor estatico com Node.js sem frameworks
