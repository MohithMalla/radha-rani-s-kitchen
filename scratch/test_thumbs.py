import urllib.request
import json
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# Let's search image URLs using DuckDuckGo HTML scraping for specific terms
def search_ddg_html(query):
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            html = r.read().decode('utf-8', errors='ignore')
            # Look for external image links
            links = re.findall(r'href="(https?://[^"]+\.(?:jpg|jpeg|png|webp))"', html, re.I)
            return links[:5]
    except Exception as e:
        return [str(e)]

# Or search Pixabay / Unsplash / Wikimedia thumbnails
def get_wiki_thumb(filename, width=640):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&titles=File:{urllib.parse.quote(filename)}&prop=imageinfo&iiprop=url&iiurlwidth={width}&format=json"
    req = urllib.request.Request(url, headers={'User-Agent': 'RadhaRaniBot/1.0 (contact@radharaniskitchen.com)'})
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read().decode('utf-8'))
            pages = data.get('query', {}).get('pages', {})
            for p in pages.values():
                info = p.get('imageinfo', [])
                if info:
                    return info[0].get('thumburl', info[0].get('url'))
    except Exception as e:
        return None

print("Gujiya thumb:", get_wiki_thumb("Gujiya1.jpg"))
print("Agarbatti thumb:", get_wiki_thumb("Agarbatti_-_Lotus_fragrance.jpg"))
