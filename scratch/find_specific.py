import urllib.request
import re

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def fetch_page_images(url):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as r:
            html = r.read().decode('utf-8', errors='ignore')
            # Extract jpg / webp images
            imgs = re.findall(r'https://[^"\'\s>]+\.(?:jpg|jpeg|png|webp)', html)
            # Filter out icons, logos, tracking pixels
            good = [img for img in imgs if not any(x in img.lower() for x in ['logo', 'icon', 'avatar', 'gravatar', 'pixel', 'advert', 'banner'])]
            return good[:5]
    except Exception as e:
        return [str(e)]

# Let's check well-known recipes for Allam Karam Podi and Andhra Thali
print("Allam podi from Sailu:", fetch_page_images("https://www.sailusfood.com/ginger-podi-recipe/"))
print("Allam podi from Archana:", fetch_page_images("https://www.archanaskitchen.com/andhra-style-allam-vellulli-karam-podi-recipe"))
print("South indian thali:", fetch_page_images("https://www.indianhealthyrecipes.com/south-indian-meals-thali/"))
print("Kajjikayalu from Swasthi:", fetch_page_images("https://www.indianhealthyrecipes.com/kajjikayalu-recipe/"))
