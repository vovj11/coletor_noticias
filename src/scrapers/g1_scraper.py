from .base_scraper import BaseScraper

class G1Scraper(BaseScraper):
    def __init__(self):
        super().__init__("https://g1.globo.com/")
    
    def coletar_noticias(self):
        soup = self.get_html()
        if not soup:
            return []
        
        manchetes = []
        seen = set()
        for item in soup.select("a.feed-post-link"):
            titulo = (item.get_text() or "").strip()
            link = item.get("href") or ""
            if not titulo:
                continue
            key = (titulo, link)
            if key in seen:
                continue
            seen.add(key)
            manchetes.append({"titulo": titulo, "link": link})
        return manchetes