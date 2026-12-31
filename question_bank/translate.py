from functools import lru_cache
from deep_translator import GoogleTranslator
@lru_cache(maxsize=5000)
def to_hindi(text):
    """English हो तो Hindi में बदलता है। Internet न हो तो मूल text लौटाता है।"""
    if not text or any('\u0900'<=c<='\u097f' for c in text): return text
    try: return GoogleTranslator(source='en',target='hi').translate(text) or text
    except Exception: return text
