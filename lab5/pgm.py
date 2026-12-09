# pip install pypdf nltk matplotlib
import re
import nltk
import matplotlib.pyplot as plt
from pypdf import PdfReader
from collections import Counter
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk import pos_tag, ne_chunk
from nltk.corpus import wordnet
from nltk.sentiment import SentimentIntensityAnalyzer

for x in ['punkt_tab', 'averaged_perceptron_tagger_eng',
          'maxent_ne_chunker_tab', 'words',
          'wordnet', 'vader_lexicon']:
    nltk.download(x)


# Read PDF
reader = PdfReader("resume.pdf")
text = ""

for page in reader.pages:
    text += (page.extract_text() or "") + "\n"

print("Extracted Text:", text)


# a) Word frequency and visualization
words = word_tokenize(text.lower())
words = [w for w in words if w.isalpha()]

freq = Counter(words)

print("\nWord Frequency:", freq)

common = freq.most_common(10)

plt.bar([w for w, c in common],
        [c for w, c in common])

plt.title("Word Frequency")
plt.xticks(rotation=45)
plt.tight_layout()


# b) Extract names, emails and phone numbers
emails = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', text)
phones = re.findall(r'\b[6-9]\d{9}\b', text)

names = []
entities = []

for sent in sent_tokenize(text):
    tree = ne_chunk(pos_tag(word_tokenize(sent)))

    for chunk in tree:
        if isinstance(chunk, nltk.Tree):
            name = " ".join(w for w, t in chunk)
            entities.append((chunk.label(), name))

            if chunk.label() == "PERSON":
                names.append(name)

print("\nNames:", names)
print("Emails:", emails)
print("Phone Numbers:", phones)


# c) Entities and relationships
print("\nEntities:", entities)

companies = re.findall(r'Company:[ \t]*([^\n]+)', text)

for company in companies:
    print("Candidate -> Associated with ->", company)

for email in emails:
    print("Resume -> Email ->", email)

for phone in phones:
    print("Resume -> Phone ->", phone)


# d) Sentiment analysis
sia = SentimentIntensityAnalyzer()
score = sia.polarity_scores(text)['compound']

if score >= 0.05:
    print("\nSentiment: Positive")
elif score <= -0.05:
    print("\nSentiment: Negative")
else:
    print("\nSentiment: Neutral")


# e) Synonyms using WordNet
keyword = input("\nEnter keyword: ")

synonyms = set()

for syn in wordnet.synsets(keyword):
    for lem in syn.lemmas():
        synonyms.add(lem.name())

print("Synonyms:", synonyms)


# f) Gender classification using declared information
gender = re.search(r'Gender:[ \t]*(\w+)', text, re.I)

print("Gender:", gender.group(1) if gender else "Not specified")

plt.show()