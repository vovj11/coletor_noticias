import os
import json
from datetime import datetime
from collections import defaultdict
from scrapers.g1_scraper import G1Scraper

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
OUT_FILE = os.path.join(DATA_DIR, "news.json")

def gerar_ranking(manchetes):
    ranking = []
    for posicao, noticia in enumerate(manchetes, start=1):
        ranking.append({
            "posicao": posicao,
            "titulo": noticia["titulo"],
            "link": noticia["link"],
        })
    return ranking

def agregar_rankings(listas, top_qtd=10):
    score_map = defaultdict(int)
    info_map = {}

    for lista in listas:
        for item in lista:
            titulo = item["titulo"]
            link = item["link"]
            posicao = item["posicao"]
            score = max(0, 100 - posicao)
            score_map[titulo] += score
            if titulo not in info_map:
                info_map[titulo] = {"titulo": titulo, "link": link}

    sorted_items = sorted(score_map.items(), key=lambda kv: kv[1], reverse=True)
    result = []

    for i, (titulo, score) in enumerate(sorted_items[:top_qtd], start=1):
        info = info_map[titulo]
        result.append({
            "posicao": i,
            "titulo": info["titulo"],
            "link": info["link"],
            "score": score,
        })
    return result

def salvar_em_json(dados):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    
    print(f"Dados salvos em {OUT_FILE}")

def exibir_ranking_agregado(agregado, data_coleta):
    print(f"\n Ranking das notícias mais relevantes (coletadas em {data_coleta})\n")
    for noticia in agregado:
        print(f"{noticia['posicao']} {noticia['titulo']}")
        print(f" {noticia['link']}")
        print(f"score: {noticia['score']}")
        print("-" * 80)

if __name__ == "__main__":

    print("Coletando notícias do G1...")
    g1 = G1Scraper().coletar_noticias()
    print(f" -> {len(g1)} do G1")

    g1_rank = gerar_ranking(g1)

    agregado = agregar_rankings([g1_rank])

    data_hoje = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dados = {
        "data_coleta": data_hoje,
        "fontes": {
            "G1": len(g1),
            "ranking_agregado": agregado
        }
    }

    salvar_em_json(dados)
    exibir_ranking_agregado(agregado, data_hoje)