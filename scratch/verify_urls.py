import urllib.request

urls = [
    ("Thali", "https://upload.wikimedia.org/wikipedia/commons/f/f5/Andhra-Telangana_Thali_served_in_restraunt%2C_India.jpg"),
    ("Bhojanam", "https://upload.wikimedia.org/wikipedia/commons/4/4a/Andhra_Bhojanam.JPG"),
    ("Allam Podi Option 1", "https://upload.wikimedia.org/wikipedia/commons/d/d5/Chutney_Powder.JPG"),
    ("Allam Podi Option 2", "https://upload.wikimedia.org/wikipedia/commons/9/97/51st_shade_of_molaga_podi.JPG"),
    ("Incense sticks", "https://upload.wikimedia.org/wikipedia/commons/9/9c/Incense_stick_Sacred_Offerings_at_Dusk.jpg"),
    ("Kajjikaya", "https://upload.wikimedia.org/wikipedia/commons/8/8e/Gujiya1.jpg")
]

headers = {'User-Agent': 'Mozilla/5.0'}
for label, u in urls:
    try:
        req = urllib.request.Request(u, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as r:
            print(f"{label}: Status {r.status}, length: {len(r.read())}")
    except Exception as e:
        print(f"{label}: Error {e}")
