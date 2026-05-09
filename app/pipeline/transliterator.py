# transliterator.py
from indic_transliteration.sanscript import transliterate, ITRANS, DEVANAGARI, HK

SCRIPT_MAP = {
    "hi": DEVANAGARI,
    "en": ITRANS,  # transliterate phonetic English to Indian script
    "ta": HK,      # Harvard-Kyoto for Tamil
    "bn": "bengali",
}

class Transliterator:
    def __init__(self, source_scheme=ITRANS):
        self.source_scheme = source_scheme

    def transliterate_text(self, text: str, target_lang: str) -> str:
        if target_lang not in SCRIPT_MAP:
            raise ValueError(f"No script defined for {target_lang}")
        return transliterate(text, self.source_scheme, SCRIPT_MAP[target_lang])
