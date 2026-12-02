import urllib.request
import urllib.parse
import json
import os

headers = {'User-Agent': 'RadhaRaniBot/1.0 (contact@radharaniskitchen.com)'}

def get_thumb(title, width=800):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&titles={urllib.parse.quote(title)}&prop=imageinfo&iiprop=url&iiurlwidth={width}&format=json"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read().decode('utf-8'))
            pages = data.get('query', {}).get('pages', {})
            for p in pages.values():
                info = p.get('imageinfo', [])
                if info:
                    return info[0].get('thumburl', info[0].get('url'))
    except Exception as e:
        print(f"Error getting thumb for {title}: {e}")
    return None

def download(url, path):
    if not url:
        return
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            with open(path, 'wb') as f:
                f.write(r.read())
            print(f"Saved {path}")
    except Exception as e:
        print(f"Failed to download {path}: {e}")

items_to_dl = [
    ("File:Agarbatti - Lotus fragrance.jpg", "public/items/agarbatti.jpg"),
    ("File:Mysore Sandal Dhoop, Bengaluru (2026) 01.jpg", "public/items/dhoop-sticks.jpg"),
    ("File:Mysore Sandal Sambrani, Bengaluru (2026).jpg", "public/items/sambrani-cups.jpg"),
    ("File:Gujiya1.jpg", "public/items/kobbari-garija.jpg"),
    ("File:Ganesh chaturthi puja 02.jpg", "public/items/pooja-essentials.jpg")
]

for title, path in items_to_dl:
    thumb = get_thumb(title)
    print(f"{title} -> {thumb}")
    download(thumb, path)
