import urllib.request
import urllib.parse
import json

# Let's search Unsplash API / direct images or other sources
def search_unsplash(query):
    url = f"https://unsplash.com/napi/search/photos?query={urllib.parse.quote(query)}&per_page=5"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read().decode('utf-8'))
            return [x['urls']['regular'] for x in data.get('results', [])]
    except Exception as e:
        return [str(e)]

print("incense:", search_unsplash("incense sticks puja"))
print("spices powder:", search_unsplash("red chili spice powder bowl"))
print("indian meal:", search_unsplash("indian vegetarian thali"))
