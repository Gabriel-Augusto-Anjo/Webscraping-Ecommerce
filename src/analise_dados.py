
import pandas as pd
from pathlib import Path

# Localizando a raiz do projeto
raiz_projeto = Path(__file__).resolve().parent.parent

# Caminho do arquivo CSV
arquivo_csv = raiz_projeto / "data" / "produtos_ecommerce.csv"

# Carregando os dados
df = pd.read_csv(arquivo_csv)

# Exibindo as primeiras linhas
print("Primeiros produtos:")
print(df.head())

# Informações gerais
print("\nInformações do conjunto de dados:")
print(df.info())

# Quantidade de registros
print("\nTotal de produtos:", len(df))

# Verificando valores ausentes
print("\nValores ausentes:")
print(df.isnull().sum())

# Verificando produtos duplicados
print("\nProdutos duplicados:")
print(df.duplicated(subset=["categoria", "nome"]).sum())

# Verificando quantidade de produtos por categoria
print("\nProdutos por categoria:")
print(df["categoria"].value_counts())


# Removendo o símbolo de moeda
df["preco"] = df["preco"].str.replace("$", "", regex=False)

# Convertendo os preços para números
df["preco"] = pd.to_numeric(df["preco"], errors="coerce")

print("\nTipo da coluna preço:")
print(df["preco"].dtype)

print("\nResumo estatístico dos preços:")
print(df["preco"].describe())
# Identificando todos os produtos duplicados
duplicados = df[
    df.duplicated(
        subset=["categoria", "nome"],
        keep=False
    )
]

# Exibindo os produtos duplicados
print("\nRegistros duplicados:")
print(
    duplicados[
        ["categoria", "nome", "preco"]
    ].sort_values(
        by=["categoria", "nome"]
    )
)

# Contando quantas vezes cada produto aparece
print("\nFrequência dos produtos:")
print(
    duplicados.groupby(
        ["categoria", "nome"]
    ).size().sort_values(ascending=False)
)

# Verificando duplicidades exatas
duplicados_exatos = df[df.duplicated(keep=False)]

print("\nRegistros exatamente duplicados:")
print(duplicados_exatos)

print("\nQuantidade de registros exatamente duplicados:")
print(df.duplicated().sum())

# Análise dos preços por categoria
analise_categoria = df.groupby("categoria")["preco"].agg(
    ["count", "mean", "min", "max"]
)

# Renomeando as colunas
analise_categoria.columns = [
    "quantidade_produtos",
    "preco_medio",
    "menor_preco",
    "maior_preco"
]

print("\nAnálise dos preços por categoria:")
print(analise_categoria.round(2))

# Caminho para salvar o resultado da análise
arquivo_analise = raiz_projeto / "data" / "analise_por_categoria.csv"

# Exportando a análise para CSV
analise_categoria.to_csv(
    arquivo_analise,
    encoding="utf-8-sig"
)

print("\nAnálise exportada com sucesso!")
print("Arquivo salvo em:", arquivo_analise)