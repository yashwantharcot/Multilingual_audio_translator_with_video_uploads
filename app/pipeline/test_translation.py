# test_translation.py
from translator import translate_text, Translator

# Option 1: MarianMT (if supported)
try:
    print("HuggingFace Translation:")
    model_translator = Translator("en", "hi")
    print(model_translator.translate("India is a beautiful country."))
except Exception as e:
    print(f"HuggingFace translation not supported: {e}")

# Option 2: Fallback (Google Translate via deep-translator)
print("\nFallback Translation:")
print(translate_text("India is a beautiful country.", "ta"))
