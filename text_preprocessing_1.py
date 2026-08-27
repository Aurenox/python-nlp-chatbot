import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
import string


# Data Preprocessing
class TextPreprocessing:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stopwords = set(stopwords.words("english"))

    def remove_punctuation(self, text):
        return text.translate(
            str.maketrans("", "", string.punctuation)
        )

    def tokenize(self, text):
        return word_tokenize(text)

    def lemmatize(self, tokens):
        return [
            self.lemmatizer.lemmatize(token)
            for token in tokens
        ]

    def remove_stopwords(self, tokens):
        return [
            token
            for token in tokens
            if token not in self.stopwords
        ]

    def preprocess(self, text):
        text = self.remove_punctuation(text)
        text = text.lower()

        tokens = self.tokenize(text)
        tokens = self.lemmatize(tokens)
        tokens = self.remove_stopwords(tokens)

        return " ".join(tokens)


# Example
print("Data Preprocessing Example")

sample_text = "Hello, How are you doing today? I am reading a book."

preprocessor = TextPreprocessing()

print("Original text:", sample_text)
print("Preprocessed text:", preprocessor.preprocess(sample_text))


# Intermediary Steps
print("\nIntermediary Steps:")

example_text = preprocessor.remove_punctuation(sample_text)
print("Remove punctuation:", example_text)

example_text = example_text.lower()
print("Lowercase:", example_text)

example_tokens = preprocessor.tokenize(example_text)
print("Tokenization:", example_tokens)

lemmatized_tokens = preprocessor.lemmatize(example_tokens)
print("Lemmatization:", lemmatized_tokens)

clean_tokens = preprocessor.remove_stopwords(lemmatized_tokens)
print("Remove Stopwords:", clean_tokens)

print("Final text:", " ".join(clean_tokens))