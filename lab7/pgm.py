import re
from collections import Counter

text = input("Enter text: ").lower()
words = re.findall(r'\b\w+\b', text)

unigram = Counter(words)
bigram = Counter(zip(words, words[1:]))
trigram = Counter(zip(words, words[1:], words[2:]))

print("Unigram:", unigram)
print("Bigram:", bigram)
print("Trigram:", trigram)

context = input("Enter sequence: ").lower().split()

# Unigram prediction
print("Unigram Prediction:", unigram.most_common(1)[0][0])

# Bigram prediction
bi = {b[1]: bigram[b] for b in bigram
      if b[0] == context[-1]}

print("Bigram Prediction:", max(bi, key=bi.get) if bi else "No prediction")

# Trigram prediction
tri = {t[2]: trigram[t] for t in trigram
       if len(context) >= 2 and t[:2] == tuple(context[-2:])}

print("Trigram Prediction:", max(tri, key=tri.get) if tri else "No prediction")