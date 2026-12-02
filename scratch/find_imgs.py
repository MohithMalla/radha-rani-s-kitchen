import urllib.request
import re
import json

def get_images(query):
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    req = urllib.request.Request(
        url, 
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    )
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            # Look for image links or img tags
            imgs = re.findall(r'(https?://[^"\']+\.(?:jpg|jpeg|png|webp))', html, re.I)
            return imgs[:10]
    except Exception as e:
        return [str(e)]

print("Telugu Thali:", get_images("traditional telugu andhra thali meal bhojanam recipe jpg"))
print("Allam Podi:", get_images("allam karam podi recipe telugu jpg"))
