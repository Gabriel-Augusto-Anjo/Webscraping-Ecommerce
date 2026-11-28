
import requests
from bs4 import BeautifulSoup

categorias = {
    "Laptops": "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops",
    "Tablets": "https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets",
    "Phones": "https://webscraper.io/test-sites/e-commerce/allinone/phones"
}

for categoria, url in categorias.items():

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    produtos = soup.select(".thumbnail")

    print("------------------------------")
    print("Categoria:", categoria)
    print("Status HTTP:", response.status_code)
    print("Produtos encontrados:", len(produtos))

    if produtos:
        primeiro = produtos[0]

        nome = primeiro.select_one("a.title")
        preco = primeiro.select_one(
            "h4.price span[itemprop='price']"
        )

        print(
            "Primeiro produto:",
            nome.get("title") if nome else "Não encontrado"
        )

        print(
            "Preço:",
            preco.get_text(strip=True) if preco else "Não encontrado"
        )
