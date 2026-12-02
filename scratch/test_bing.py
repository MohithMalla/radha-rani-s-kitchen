import urllib.request
import json
import re

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}

def search_bing(query):
    url = f"https://www.bing.com/images/search?q={urllib.parse.quote(query)}&first=1"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            html = r.read().decode('utf-8', errors='ignore')
            m = re.findall(r'murl&quot;:&quot;(https?://[^&]+)&quot;', html)
            return m[:5]
    except Exception as e:
        return [str(e)]

queries = {
    "allam_podi": "allam karam podi recipe bowl",
    "telugu_thali": "traditional andhra thali meal bhojanam",
    "kobbari_garija": "kajjikayalu recipe traditional sweet",
    "agarbatti": "incense sticks agarbatti puja pooja",
    "dhoop_sticks": "dhoop sticks pooja incense",
    "sambrani_cups": "sambrani havan cups dhoop pooja"
}

results = {}
for k, q in queries.items():
    imgs = search_bing(q)
    results[k] = imgs
    print(k, "->", len(imgs), "found")

with open("scratch/search_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("Done saving scratch/search_results.json")
