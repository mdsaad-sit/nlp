#pip install sumy nltk "transformers<5" torch

import nltk
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer
from transformers import pipeline

nltk.download('punkt_tab')

text = """The city launched a new electric bus service.
The buses will reduce air pollution.
The city plans to add more electric buses next year.
Residents welcomed the new initiative."""

# Extractive Summarization
parser = PlaintextParser.from_string(text, Tokenizer("english"))
summarizer = LexRankSummarizer()

extractive = " ".join(str(s) for s in summarizer(parser.document, 2))

print("Extractive:", extractive)

# Abstractive Summarization
summarizer = pipeline("summarization", model="google-t5/t5-small")

abstractive = summarizer(text, max_length=40, min_length=10)[0]["summary_text"]

print("Abstractive:", abstractive)

# Comparison
print("Original Words:", len(text.split()))
print("Extractive Words:", len(extractive.split()))
print("Abstractive Words:", len(abstractive.split()))