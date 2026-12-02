import urllib.request
import urllib.parse
import json

def search_wikimedia(query):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch={urllib.parse.quote(query)}&gsrnamespace=6&prop=imageinfo&iiprop=url&format=json"
    req = urllib.request.Request(url, headers={'User-Agent': 'RadhaRaniApp/1.0 (contact@radharaniskitchen.com)'})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read().decode('utf-8'))
            pages = data.get('query', {}).get('pages', {})
            urls = []
            for p in pages.values():
                info = p.get('imageinfo', [])
                if info and 'url' in info[0]:
                    urls.append((p.get('title', ''), info[0]['url']))
            return urls
    except Exception as e:
        return [str(e)]

for q in ["Gujiya", "Karanji", "Incense India", "Pooja", "Havan"]:
    res = search_wikimedia(q)
    print(q, "->", res[:2])
