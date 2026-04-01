import json
from collections import defaultdict

# Chargement du fichier memory.json
with open("memory.json", "r") as f:
    data = json.load(f)

# Nouveau format : un dictionnaire regroupé par "action"
grouped = defaultdict(list)

for entry in data:
    action = entry.get("action", "unknown")
    grouped[action].append(entry)

# Sauvegarde dans un nouveau fichier memory_grouped.json
with open("memory_grouped.json", "w") as f:
    json.dump(grouped, f, indent=4)

print("✅ Fichier memory_grouped.json généré avec succès.")
