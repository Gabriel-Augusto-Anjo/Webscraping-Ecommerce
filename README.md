# Web Scraping de Produtos de E-commerce

Projeto desenvolvido em Python com o objetivo de praticar técnicas de Web Scraping, extração, armazenamento e análise de dados de produtos de um site de comércio eletrônico.

A aplicação coleta informações de produtos de diferentes categorias, organiza os dados em arquivos CSV e utiliza Pandas para realizar verificações de qualidade e análises estatísticas.

## Objetivos do projeto

- Compreender a estrutura HTML de páginas web.
- Realizar requisições HTTP utilizando Python.
- Extrair informações com BeautifulSoup.
- Armazenar os dados coletados em arquivos CSV.
- Verificar a qualidade dos dados com Pandas.
- Analisar preços e quantidades de produtos por categoria.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da aplicação |
| Requests | Requisições HTTP |
| BeautifulSoup | Extração de informações do HTML |
| Pandas | Tratamento e análise dos dados |
| CSV | Armazenamento dos resultados |
| Git e GitHub | Versionamento do projeto |

## Fonte dos dados

Os dados foram coletados no ambiente de demonstração do Web Scraper:

https://webscraper.io/test-sites/e-commerce/allinone

Foram analisadas três categorias:

- Laptops
- Tablets
- Phones

## Estrutura do projeto

```text
webscraping-ecommerce/
│
├── data/
│   ├── produtos_ecommerce.csv
│   └── analise_por_categoria.csv
│
├── src/
│   ├── main.py
│   └── analise_dados.py
│
├── docs/
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Dados coletados

Para cada produto, foram extraídas as seguintes informações:

- Categoria do produto.
- Nome.
- Preço.
- Descrição.
- Quantidade de avaliações.

A coleta resultou em **141 registros**, distribuídos da seguinte maneira:

| Categoria | Quantidade |
|---|---:|
| Laptops | 117 |
| Tablets | 21 |
| Phones | 3 |
| **Total** | **141** |

## Análise dos dados

Após a coleta, foi utilizado Pandas para verificar a qualidade dos dados e realizar análises estatísticas.

As verificações realizadas foram:

- Identificação de valores ausentes.
- Verificação de registros com categoria e nome repetidos.
- Identificação de duplicidades exatas.
- Conversão dos preços para valores numéricos.
- Cálculo de preço médio, mínimo e máximo por categoria.

### Resultados da análise

| Categoria | Preço médio | Menor preço | Maior preço |
|---|---:|---:|---:|
| Laptops | $909.39 | $295.99 | $1,799.00 |
| Tablets | $232.04 | $69.99 | $603.99 |
| Phones | $64.32 | $24.99 | $109.99 |

Os resultados representam os produtos disponíveis nas páginas analisadas durante a execução da coleta.

## Como executar o projeto

### 1. Pré-requisitos

É necessário ter Python instalado na máquina.

### 2. Clonar o repositório

```bash
git clone github.com/Gabriel-Augusto-Anjo/Webscraping-Ecommerce
```

Entre na pasta do projeto:

```bash
cd webscraping-ecommerce
```

### 3. Criar um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```bash
venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Executar a coleta

```bash
python src/main.py
```

O arquivo `produtos_ecommerce.csv` será gerado na pasta `data`.

### 6. Executar a análise

```bash
python src/analise_dados.py
```

O arquivo `analise_por_categoria.csv` será gerado na pasta `data`.

## Aprendizados

O desenvolvimento deste projeto permitiu praticar conceitos fundamentais de engenharia de dados, incluindo:

- Extração de dados de fontes web.
- Interpretação e manipulação de HTML.
- Armazenamento de dados estruturados.
- Verificação de qualidade dos dados.
- Processamento e análise com Pandas.
- Versionamento de código com Git.

## Possíveis melhorias futuras

- Registrar data e horário de cada coleta.
- Monitorar variações de preços.
