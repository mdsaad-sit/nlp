# pip install beautifulsoup4 pyspellchecker

import re
from bs4 import BeautifulSoup
from spellchecker import SpellChecker

with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()

text = BeautifulSoup(text, "html.parser").get_text(separator=" ")

text = text.lower()

text = re.sub(r"https?://\S+|www\.\S+", '', text)

text = re.sub(r"\s+", ' ', text)

sentences = text.split('.')
sentences = [s.strip() for s in sentences if s.strip()]
sentences = list(dict.fromkeys(sentences))
text = ". ".join(sentences)

spell = SpellChecker()
words = text.split()

corrected = []

for w in words:
    if w.isalpha():
        corrected.append(spell.correction(w) or w)
    else:
        corrected.append(w)

text = " ".join(corrected)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)

print(text)