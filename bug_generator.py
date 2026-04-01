import random
import subprocess
import time
import os


TEMPLATES = [
    {
        "name": "function_without_colon",
        "code": """def greet(name)\n    print("Hello " + name)""",
        "description": "Oublie de ':'"
    },
    {
        "name": "undefined_variable",
        "code": """age = 20\nprint(resultat)""",
        "description": "Variable non définie"
    },
    {
        "name": "indentation_error",
        "code": """def say_hi():\nprint("hi")""",
        "description": "Indentation manquante"
    },
    {
        "name": "type_error_concat",
        "code": """age = 25\nprint("J'ai " + age + " ans")""",
        "description": "Concaténation str + int"
    },
]


import json

def train_ai_loop(n=200):
    for i in range(n):
        print(f"\n🔁 Entraînement IA - Épisode {i + 1}/{n}")

        generate_buggy_file()  # Génère un nouveau bug
        time.sleep(0.3)  # Petit délai (optionnel)

        result = subprocess.run(
            ["python", "ai_debugger.py"],
            capture_output=True,
            text=True,
            encoding="utf-8",  # 🧠 Ajoute ceci
            cwd=os.path.dirname(__file__)
        )

        # Affiche le contenu de memory.json après chaque épisode
        try:
            time.sleep(0.1)  # Petit délai pour éviter les problèmes de synchronisation
            with open("memory.json", "r") as f:
                memory = json.load(f)
                #for entry in memory:
                    #print(entry)
        except FileNotFoundError:
            print("⚠️ Le fichier memory.json n'existe pas encore.")

        time.sleep(0.5)  # Pause pour laisser respirer

def generate_buggy_file():
    bug = random.choice(TEMPLATES)
    print(f"🐛 Bug généré : {bug['description']} ({bug['name']})\n")
    with open("buggy_code.py", "w") as f:
        f.write(bug["code"])
    print("✅ Fichier buggy_code.py généré avec succès.")
if __name__ == "__main__":
    train_ai_loop(200)  # Lancer 100 épisodes d'entraînement


