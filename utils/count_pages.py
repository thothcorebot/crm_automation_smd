import os
from pypdf import PdfReader

directories = [
    "/Users/claw/Downloads/Original Reports/HubSpot/",
    "/Users/claw/Downloads/Original Reports/SalesForce/"
]

files_data = []

print("Scanning for Heavyweights...")

for folder in directories:
    if not os.path.exists(folder):
        continue
        
    for filename in os.listdir(folder):
        if filename.lower().endswith(".pdf"):
            path = os.path.join(folder, filename)
            try:
                reader = PdfReader(path)
                page_count = len(reader.pages)
                files_data.append((filename, page_count, folder.split("/")[-2])) # Name, Pages, Source
            except Exception:
                pass

# Sort by page count (descending)
files_data.sort(key=lambda x: x[1], reverse=True)

print("\n🏆 THE HEAVYWEIGHT CHAMPIONS (Most Pages) 🏆")
print("-" * 60)
for i, (name, count, source) in enumerate(files_data[:10]):
    print(f"{i+1}. [{count} pages] ({source}) {name}")
print("-" * 60)
