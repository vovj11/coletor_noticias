import requests
from bs4 import BeautifulSoup

class BaseScraper:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_html(self, url=None):
        url = url or self.base_url
        try:
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            return BeautifulSoup(resp.text, "html.parser")
        except Exception as e:
            print(f"[Erro] falha ao acessar {url}: {e}")
            return None
        
    def coletar_noticias(self):
        raise NotImplementedError("Este método deve ser implementado pelas subclasses.")