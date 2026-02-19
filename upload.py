from transformers import AutoModelForSequenceClassification, AutoTokenizer

model_path = "model_output"

model = AutoModelForSequenceClassification.from_pretrained(model_path)
tokenizer = AutoTokenizer.from_pretrained(model_path)

model.push_to_hub("Sushantak17/exam-model")
tokenizer.push_to_hub("Sushantak17/exam-model")

print("Upload successful")
