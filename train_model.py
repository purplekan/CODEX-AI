from datasets import load_dataset
from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments

# 📁 Charger le dataset
dataset = load_dataset("json", data_files="memory_finetune_v2.jsonl", split="train")

# 🧠 Préparer les données
tokenizer = T5Tokenizer.from_pretrained("final_model_2")

def preprocess(example):
    inputs = tokenizer(example["input"], padding="max_length", truncation=True, max_length=128, return_tensors="pt")
    targets = tokenizer(example["expected"], padding="max_length", truncation=True, max_length=32, return_tensors="pt")
    return {
        "input_ids": inputs["input_ids"][0()],
        "attention_mask": inputs["attention_mask"][0],
        "labels": targets["input_ids"][0]
    }

tokenized_dataset = dataset.map(preprocess)

# 🧠 Charger le modèle T5
model = T5ForConditionalGeneration.from_pretrained("final_model_2")

# 🏋️ Paramètres d'entraînement
training_args = TrainingArguments(
    output_dir="final_model_3",
    num_train_epochs=10,
    per_device_train_batch_size=4,
    logging_steps=10,
    save_strategy="epoch",
    save_total_limit=2,
    learning_rate=2e-5,
    fp16=False,  # True si tu as une GPU compatible
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset
)

# 🚀 Entraîner le modèle
trainer.train()

model.save_pretrained("final_model_3", safe_serialization=True)
tokenizer.save_pretrained("final_model_3")
# 🏁 Fin

print("✅ Modèle entraîné et sauvegardé avec succès !")
