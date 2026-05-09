from transformers import MarianMTModel, MarianTokenizer
import torch
from deep_translator import GoogleTranslator

LANGUAGE_PAIR_MAP = {
    "en": {
        "hi": "Helsinki-NLP/opus-mt-en-hi",
        "ta": "Helsinki-NLP/opus-mt-en-ta",
        "bn": "Helsinki-NLP/opus-mt-en-bn"
    },
    "hi": {
        "en": "Helsinki-NLP/opus-mt-hi-en"
    }
    # Add more pairs as needed
}

# 1. HuggingFace Transformer Translation
class TransformerTranslator:
    def __init__(self, src_lang: str, tgt_lang: str):
        self.model_name = LANGUAGE_PAIR_MAP[src_lang][tgt_lang]
        self.tokenizer = MarianTokenizer.from_pretrained(self.model_name)
        self.model = MarianMTModel.from_pretrained(self.model_name)

    def translate(self, text: str) -> str:
        batch = self.tokenizer.prepare_seq2seq_batch([text], return_tensors="pt")
        with torch.no_grad():
            generated = self.model.generate(**batch)
        return self.tokenizer.decode(generated[0], skip_special_tokens=True)

# 2. Deep Translator Fallback or Fast API-based Translation
def translate_text(text: str, source_lang: str = "auto", target_lang: str = "hi") -> str:
    try:
        return GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    except Exception as e:
        print(f"[Translation Error] {e}")
        return "[Translation Failed]"
