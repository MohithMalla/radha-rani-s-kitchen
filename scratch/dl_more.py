import urllib.request
import re

headers = {'User-Agent': 'Mozilla/5.0'}

# Let's search Wikimedia API for "chutney powder" and "idli podi" and download candidates
def dl(url, path):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as r:
            with open(path, 'wb') as f:
                f.write(r.read())
            print(f"Downloaded {path}")
    except Exception as e:
        print(f"Error {path}: {e}")

dl('https://upload.wikimedia.org/wikipedia/commons/d/d5/Chutney_Powder.JPG', 'public/items/allam-podi.jpg')
dl('https://upload.wikimedia.org/wikipedia/commons/9/97/51st_shade_of_molaga_podi.JPG', 'public/items/karam-podi.jpg')
dl('https://upload.wikimedia.org/wikipedia/commons/8/8e/Gujiya1.jpg', 'public/items/garijalu.jpg')
dl('https://upload.wikimedia.org/wikipedia/commons/c/cb/Agarbatti_-_Lavender_fragrance.jpg', 'public/items/agarbatti.jpg')
dl('https://upload.wikimedia.org/wikipedia/commons/7/7f/Agarbatti_-_Lotus_fragrance.jpg', 'public/items/dhoop-sticks.jpg')
