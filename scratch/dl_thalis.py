import urllib.request

headers = {'User-Agent': 'Mozilla/5.0'}

def download_file(url, target_path):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = r.read()
            with open(target_path, 'wb') as f:
                f.write(data)
            print(f"Downloaded {target_path} ({len(data)} bytes)")
    except Exception as e:
        print(f"Failed {url}: {e}")

download_file('https://upload.wikimedia.org/wikipedia/commons/4/4a/Andhra_Bhojanam.JPG', 'public/items/andhra-bhojanam.jpg')
download_file('https://upload.wikimedia.org/wikipedia/commons/d/d6/SOUTH_INDIAN_VEGETARIAN_THALI.jpg', 'public/items/south-indian-thali.jpg')
