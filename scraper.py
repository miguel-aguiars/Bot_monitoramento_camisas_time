import requests
import pandas as pd

URL = "https://fakestoreapi.com/products"

def buscar_produtos():
    response = requests.get(URL)
    data = response.json()

    produtos = []

    for item in data:
        if "shirt" in item["title"].lower():
            produtos.append({
                "site": "FakeStore",
                "nome": item["title"],
                "preco": f"R$ {item['price']}",
                "link": item["image"]
            })

    return produtos


def salvar_csv(dados):
    df = pd.DataFrame(dados)
    df.to_csv("produtos.csv", index=False)

    print("✅ produtos.csv salvo!")


if __name__ == "__main__":
    dados = buscar_produtos()

    print(f"📦 Encontrados: {len(dados)} produtos")

    salvar_csv(dados)