import urllib.request
import urllib.parse
import json
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def get_ddg_images(query):
    # Step 1: get vqd
    url = f"https://duckduckgo.com/?q={urllib.parse.quote(query)}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            content = r.read().decode('utf-8', errors='ignore')
            m = re.search(r'vqd=([\d-]+)&', content)
            if not m:
                m = re.search(r'vqd="([^"]+)"', content)
            if not m:
                return []
            vqd = m.group(1)

        # Step 2: request i.js
        i_url = f"https://duckduckgo.com/i.js?q={urllib.parse.quote(query)}&o=json&p=1&s=0&u=bing&f=,,,&l=us-en&vqd={vqd}"
        req2 = urllib.request.Request(i_url, headers=headers)
        with urllib.request.urlopen(req2, timeout=5) as r2:
            data = json.loads(r2.read().decode('utf-8', errors='ignore'))
            results = [item['image'] for item in data.get('results', [])[:6]]
            return results
    except Exception as e:
        return [str(e)]

queries = {
    "allam_podi": "allam karam podi recipe",
    "andhra_thali": "south indian andhra vegetarian thali meal",
    "kajjikayalu": "kajjikayalu karjikai traditional sweet",
    "agarbatti": "puja agarbatti incense sticks",
    "dhoop_sticks": "pooja dhoop sticks incense",
    "sambrani_cups": "sambrani dhoop cups pooja"
}

out = {}
for k, q in queries.items():
    imgs = get_ddg_images(q)
    out[k] = imgs
    print(k, ":", imgs[:2])

with open("scratch/ddg_imgs.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
