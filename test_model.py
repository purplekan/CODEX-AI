import json
from transformers import T5Tokenizer, T5ForConditionalGeneration

# Chargement du tokenizer (base) et du modèle fine-tuné
tokenizer = T5Tokenizer.from_pretrained("final_model_3")
model = T5ForConditionalGeneration.from_pretrained("final_model_3")

# Chargement des cas de test
with open("test_cases.jsonl", "r", encoding="utf-8") as f:
    test_cases = [json.loads(line) for line in f if line.strip()]

# Prédictions
for case in test_cases:
    input_text = case["input"]
    expected_action = case["expected"]

    # Tokenisation
    inputs = tokenizer(input_text, return_tensors="pt")
    output_ids = model.generate(**inputs, max_length=20)
    predicted_action = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    # Résultat
    print(f"🧩 Entrée       : {input_text}")
    print(f"🎯 Attendu     : {expected_action}")
    print(f"🔮 Prédit      : {predicted_action}")
    print("✅" if predicted_action == expected_action else "❌", end="\n\n")
