from transformers import pipeline

# Load the translation model
translator = pipeline("translation_en_to_hi", model="Helsinki-NLP/opus-mt-en-hi")

text = input("Enter text in English: ")

# Translate to Hindi
result = translator(text, max_length=100)

# Print the translated text
print("\n--- Translated Text (Hindi) ---\n")
print(result[0]['translation_text'])