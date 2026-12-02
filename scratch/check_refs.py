import os

matches = []
for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith(('.jsx', '.js', '.tsx', '.ts')):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'prasadams' in content or 'pooja' in content.lower():
                    matches.append(path)

print("Files referencing prasadams or pooja:", matches)
