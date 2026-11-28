
import requests
import csv
from pathlib import Path
from bs4 import BeautifulSoup

# Categorias e respectivas URLs
categorias = {
    "Laptops": "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops",
    "Tablets": "https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets",
    "Phones": "https://webscraper.io/test-sites/e-commerce/allinone/phones"
}

# Lista que armazenará todos os produtos
lista_produtos = []

# Percorrendo as categorias
for categoria, url in categorias.items():

    print(f"\nColetando categoria: {categoria}")

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    produtos_html = soup.select(".thumbnail")

    # Extraindo os dados de cada produto
    for produto in produtos_html:

        nome = produto.select_one("a.title")
        preco = produto.select_one(
            "h4.price span[itemprop='price']"
        )
        descricao = produto.select_one("p.description")
        avaliacoes = produto.select_one(".review-count span")

        dados_produto = {
            "categoria": categoria,
            "nome": nome.get("title") if nome else "",
            "preco": preco.get_text(strip=True) if preco else "",
            "descricao": descricao.get_text(strip=True) if descricao else "",
            "avaliacoes": int(avaliacoes.get_text(strip=True)) if avaliacoes else 0
        }

        lista_produtos.append(dados_produto)

    print("Produtos encontrados:", len(produtos_html))


# Criando o caminho da pasta data
raiz_projeto = Path(__file__).resolve().parent.parent
pasta_data = raiz_projeto / "data"
pasta_data.mkdir(exist_ok=True)

arquivo_csv = pasta_data / "produtos_ecommerce.csv"

# Exportando os dados para CSV
with open(arquivo_csv, "w", newline="", encoding="utf-8-sig") as arquivo:

    colunas = [
        "categoria",
        "nome",
        "preco",
        "descricao",
        "avaliacoes"
    ]

    escritor = csv.DictWriter(arquivo, fieldnames=colunas)

    escritor.writeheader()
    escritor.writerows(lista_produtos)


print("\nColeta finalizada!")
print("Total de produtos:", len(lista_produtos))
print("Arquivo salvo em:", arquivo_csv.resolve())
