import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.chat.util import Chat, reflections
import string


# =========================
# TEXT PREPROCESSING
# =========================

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


# =========================
# BASIC RULE-BASED CHATBOT
# =========================

def basic_chatbot_response(user_input):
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


# =========================
# NLTK RULE-BASED CHATBOT
# =========================

pairs = [
    [
        r"hi|hello|hey",
        [
            "Hello! 👋 How can I help you?",
            "Hey there! 😊 What can I do for you?",
            "Hi! 🌟 Nice to meet you!"
        ]
    ],

    [
        r"(.*)how are you",
        [
            "I'm doing great! 🤖 How can I help you?",
            "I'm just a chatbot, but I'm ready to help! 😊",
            "I'm working perfectly! 🚀 What would you like to know?"
        ]
    ],

    [
        r"(.*)your name",
        [
            "I'm your friendly chatbot! 🤖",
            "You can call me ChatBot! 😊",
            "I'm a simple rule-based chatbot."
        ]
    ],

    [
        r"bye|goodbye",
        [
            "Goodbye! 👋 Have a wonderful day!",
            "See you later! 😊 Take care!",
            "Bye! 🌟 Hope to chat with you again soon!"
        ]
    ],

    [
        r"thank you|thanks",
        [
            "You're very welcome! 😊",
            "Happy to help! 🤝",
            "Anytime! 🌟"
        ]
    ],

    [
        r"(.*)",
        [
            "Hmm 🤔 I'm not sure I understand. Could you try asking another way?",
            "Sorry! 😅 Could you please rephrase your question?",
            "I'm still learning! 🤖 Try asking me something else."
        ]
    ]
]

chatbot = Chat(pairs, reflections)


# =========================
# RUN NLTK CHATBOT
# =========================

print("NLTK Rule-Based Chatbot")
print("Chatbot: Hello! How can I help you?")
print("Type 'exit' to end the conversation.\n")

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! Have a great day!")
        break

    response = chatbot.respond(user_input)

    print("Chatbot:", response)