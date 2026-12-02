import urllib.request
import os

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def download_file(url, target_path):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = r.read()
            with open(target_path, 'wb') as f:
                f.write(data)
            print(f"Downloaded {target_path} ({len(data)} bytes)")
            return True
    except Exception as e:
        print(f"Failed {url}: {e}")
        return False

os.makedirs('public/items', exist_ok=True)
download_file('https://upload.wikimedia.org/wikipedia/commons/f/f5/Andhra-Telangana_Thali_served_in_restraunt%2C_India.jpg', 'public/items/telugu-thali.jpg')
