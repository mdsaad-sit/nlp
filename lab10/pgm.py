import nltk
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

nltk.download('punkt_tab')

text = """The city launched a new electric bus service on Monday.
The electric buses will reduce air pollution and traffic noise.
The city plans to add more electric buses next year.
Officials said the service will improve public transport.
Residents welcomed the new initiative."""


# Extractive Summarization
parser = PlaintextParser.from_string(text, Tokenizer("english"))

summarizer = LexRankSummarizer()

extractive = " ".join(str(s) for s in summarizer(parser.document, 2))

print("Extractive Summary:", extractive)


# Abstractive Summarization
tokenizer = AutoTokenizer.from_pretrained("google-t5/t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google-t5/t5-small")

inputs = tokenizer("summarize: " + text, return_tensors="pt",
                   max_length=512, truncation=True)

output = model.generate(**inputs, max_new_tokens=60)

abstractive = tokenizer.decode(output[0], skip_special_tokens=True)

print("\nAbstractive Summary:", abstractive)


# Comparison
print("\nOriginal Word Count:", len(text.split()))
print("Extractive Word Count:", len(extractive.split()))
print("Abstractive Word Count:", len(abstractive.split()))