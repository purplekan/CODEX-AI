import subprocess
import json
from datetime import datetime
import os

def run_code():
    try:
        result = subprocess.run(
            ['python', 'buggy_code.py'],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.stdout, result.stderr
    except Exception as e:
        return "", str(e)


def fix_code(action):
    if action == "add_colon_to_function":
        with open("buggy_code.py", "r") as f:
            lines = f.readlines()

        for i, line in enumerate(lines):
            if "def" in line and not line.strip().endswith(":"):
                lines[i] = line.strip() + ":\n"  # Ajout du ':'

        with open("buggy_code.py", "w") as f:
            f.writelines(lines)

        print("🔧 Code corrigé automatiquement.")


    elif action == "fix_name_error":

        with open("buggy_code.py", "r") as f:

            lines = f.readlines()

        for i, line in enumerate(lines):

            if "NameError" in line:
                # Extraire le nom de la variable manquante

                missing_var = line.split("'")[1]

                # Ajouter une initialisation par défaut au début du fichier

                lines.insert(0, f"{missing_var} = None  # Initialisation par défaut\n")

                break

        with open("buggy_code.py", "w") as f:

            f.writelines(lines)

        print(f"🔧 Correction automatique : la variable '{missing_var}' a été initialisée.")


    elif action == "fix_indentation":

        with open("buggy_code.py", "r") as f:

            lines = f.readlines()

        corrected_lines = []

        for line in lines:

            # Ajouter une indentation si nécessaire

            if line.strip() and not line.startswith(" "):

                corrected_lines.append("    " + line)

            else:

                corrected_lines.append(line)

        with open("buggy_code.py", "w") as f:

            f.writelines(corrected_lines)

        print("🔧 Correction automatique : indentation corrigée.")

    elif action == "fix_undefined_variable":
        with open("buggy_code.py", "r") as f:
            code = f.readlines()

        for line in code:
            if "print(" in line and "(" in line:
                parts = line.split("(")[1].split(")")[0].split("+")
                for part in parts:
                    var = part.strip().replace('"', "").replace("'", "")
                    if var.isidentifier():
                        missing_var = var
                        break

        # 🛡️ Fallback au cas où aucun nom de variable ne serait extrait
        if "missing_var" not in locals():
            missing_var = "inconnue"

        # Correction brute
        code.insert(0, f"{missing_var} = 'valeur par défaut'\n")
        with open("buggy_code.py", "w") as f:
            f.writelines(code)

        print(f"🔧 Correction automatique : la variable '{missing_var}' a été initialisée.")


    elif action == "fix_type_error":

        with open("buggy_code.py", "r") as f:

            lines = f.readlines()

        for i, line in enumerate(lines):

            if '+' in line and ('"' in line or "'" in line):

                parts = line.split('+')

                new_line = ""

                for part in parts:

                    part_strip = part.strip()

                    if (

                            not part_strip.startswith('"')

                            and not part_strip.startswith("'")

                            and not part_strip.startswith("str(")

                            and not part_strip.endswith('"')

                            and not part_strip.endswith("'")

                            and not part_strip.endswith(")")

                    ):
                        part = f"str({part_strip})"

                    new_line += part + ' + '

                new_line = new_line.rstrip(' + ') + '\n'

                lines[i] = new_line

        with open("buggy_code.py", "w") as f:

            f.writelines(lines)

        print("🔧 Correction améliorée de TypeError par encapsulation propre.")


def main():
    print("🔁 Lancement du débogueur IA...\n")

    output, error = run_code()

    if not error:
        print("✅ Exécution réussie :")
        log_performance("No Error", "none", "success")
        print(output)
        return

    # Erreur détectée
    print("❌ Erreur détectée :")
    print(error)

    action = check_memory_for_solution(error)
    if not action:
        action = analyse_error(error)

    if action:
        fix_code(action)

        # 🔥 Enregistrer l'action TOUT DE SUITE, qu'elle réussisse ou non
        save_to_memory(error, action)

        # Tester à nouveau le code après correction
        output2, error2 = run_code()

        if not error2:
            print("✅ Correction réussie.")
            log_performance(error, action, "success")
        else:
            print("❌ Correction échouée, erreur toujours présente.")
            log_performance(error, action, "fail")

        print("\n🔁 Passage au prochain fichier...\n")
        return

    else:
        print("💥 Aucune action corrective définie pour cette erreur.")
        log_performance(error, "none", "fail")



def log_performance(error_msg, action, result):
    with open("performance_log.csv", "a") as f:
        f.write(f'"{error_msg.strip()[:50]}","{action}","{result}"\n')

def check_memory_for_solution(error_msg):
    memory = load_memory()
    for entry in memory:
        if entry["error"] in error_msg:
            print("🧠 Erreur reconnue grâce à la mémoire.")
            print(f"💡 Solution connue : {entry['action']}")
            return entry["action"]
    return None


def analyse_error(error_msg):
    if "expected ':'" in error_msg:
        print("💡 Correction suggérée : Ajouter ':' à la fin de la ligne de la fonction.")
        return "add_colon_to_function"

    elif "NameError" in error_msg:
        print("💡 Correction suggérée : Vérifier les noms de variables.")
        return "fix_name_error"

    elif "IndentationError" in error_msg:
        print("💡 Correction suggérée : Corriger l’indentation (espaces/tabs).")
        return "fix_indentation"

    elif "TypeError" in error_msg:
        print("💡 Correction suggérée : Vérifier les types utilisés dans les opérations.")
        return "fix_type_error"

    else:
        print("❓ Erreur non reconnue. IA pas encore entraînée pour ça.")
        return None


def load_memory():
    try:
        with open("memory.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_to_memory(error_msg, action):
    print("📝 Enregistrement dans memory.json...")  # Ajout du message
    memory = load_memory()
    entry = {
        "timestamp": datetime.now().isoformat(),
        "error": error_msg.strip(),
        "action": action
    }
    memory.append(entry)
    with open("memory.json", "w") as f:
        json.dump(memory, f, indent=4)
        print("📝 Enregistrement terminé.")
if __name__ == "__main__":
    main()


# This code is a simple AI debugger that runs a Python script and captures its output and errors.
# It then analyzes the error message and suggests a correction if possible.
# The code is designed to be run as a standalone script and can be modified to suit specific needs.
# The AI debugger can be further enhanced by adding more error analysis and correction capabilities.
# The code is structured to be easily extendable for future improvements.
# The AI debugger can be integrated with a larger system for automated debugging and correction.
