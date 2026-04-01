import json

# 🔍 Fichiers en entrée et sortie
MEMORY_FILE = "memory.json"
OUTPUT_FILE = "training_data.jsonl"

def simplify_error(raw_error: str) -> str:
    """
    🔄 Nettoie le message d'erreur pour en garder l'essence (résumé utile pour l'IA).
    """
    if "SyntaxError" in raw_error:
        return "SyntaxError: " + raw_error.split("SyntaxError:")[1].strip()
    elif "NameError" in raw_error:
        return "NameError: " + raw_error.split("NameError:")[1].strip()
    elif "IndentationError" in raw_error:
        return "IndentationError: " + raw_error.split("IndentationError:")[1].strip()
    elif "TypeError" in raw_error:
        return "TypeError: " + raw_error.split("TypeError:")[1].strip()
    else:
        return raw_error.strip()

def convert_memory_to_dataset():
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        memory = json.load(f)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        for entry in memory:
            error = simplify_error(entry["error"])
            action = entry["action"]

            if error and action:
                json_line = {"input": error, "output": action}
                out.write(json.dumps(json_line) + "\n")

    print(f"✅ Dataset généré dans {OUTPUT_FILE} ({len(memory)} exemples)")

if __name__ == "__main__":
    convert_memory_to_dataset()
