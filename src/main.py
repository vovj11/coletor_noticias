import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import os

def coletar_noticias_g1():
    url = "https://g1.globo.com/"
    resposta = requests.get(url)
    soup = BeautifulSoup(resposta.text, "html.parser")

    manchetes = []
    for item in soup.select("a.feed-post-link"):
        titulo = item.get_text().strip()
        link = item["href"]
        if titulo not in manchetes:
            manchetes.append({"titulo": titulo, "link": link})
            
    return manchetes

def gerar_ranking(manchetes):
    ranking = []
    for posicao, noticia in enumerate(manchetes, start=1):
        ranking.append({
            "posicao": posicao,
            "titulo": noticia["titulo"],
            "link": noticia["link"],
        })
    return ranking


def salvar_em_json(ranking):
    data_hoje = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    caminho = "../data/news.json"

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump({
            "data_coleta": data_hoje,
            "noticias": ranking
        }, arquivo, ensure_ascii=False, indent=4)
    
    print(f"Dados salvos em {caminho}")

def exibir_ranking():
    caminho_arquivo = "../data/news.json"

    if not os.path.exists(caminho_arquivo):
        print("Nenhum arquivo de notícias encontrado. Execute a coleta primeiro.")
        return
    
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        noticias = dados["noticias"]
        data_coleta = dados["data_coleta"]

    print(f"\n Ranking das notícias mais relevantes (coletadas em {data_coleta})\n")
    for noticia in noticias[:10]:
        print(f"{noticia['posicao']} {noticia['titulo']}")
        print(f" {noticia['link']}")
        print("-" * 80)

if __name__ == "__main__":

    print("Coletando notícias do G1...")
    manchetes = coletar_noticias_g1()
    print(f"{len(manchetes)} manchetes encontradas.")

    ranking = gerar_ranking(manchetes)
    salvar_em_json(ranking)

    exibir_ranking()