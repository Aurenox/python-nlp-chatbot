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
            token for token in tokens
            if token not in self.stopwords
        ]

    def preprocess(self, text):
        text = self.remove_punctuation(text)
        text = text.lower()
        tokens = self.tokenize(text)
        tokens = self.lemmatize(tokens)

        return " ".join(tokens)


# Basic Rule-Based Chatbot
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"

    elif "how are you" in user_input:
        return "I am just a chatbot. I don't have feelings."

    elif "your name" in user_input:
        return "I am a chatbot. How can I help you?"

    elif "bye" in user_input:
        return "Goodbye! Have a great day!"

    else:
        return "I'm sorry, I don't understand your question."


print("Basic Rule-Based Chatbot")

preprocessor = TextPreprocessing()

print("\nChatbot: Hello! How can I help you?")

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! Have a great day!")
        break

    response = chatbot_response(user_input)
    print("Chatbot:", response)