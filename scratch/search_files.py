import urllib.request
import urllib.parse
import json

headers = {'User-Agent': 'RadhaRaniBot/1.0 (contact@radharaniskitchen.com)'}

def search_files(term):
    url = f"https://commons.wikimedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(term)}&srnamespace=6&format=json"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=6) as r:
            data = json.loads(r.read().decode('utf-8'))
            return [x['title'] for x in data.get('query', {}).get('search', [])[:5]]
    except Exception as e:
        return [str(e)]

for term in ["incense sticks", "dhoop incense", "sambrani", "havan cup", "camphor puja", "murmura laddu", "puffed rice"]:
    print(term, "->", search_files(term))
