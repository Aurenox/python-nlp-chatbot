import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.chat.util import Chat,reflections
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

import random
import string

# data preprocessing
class TextPreprocessing:
    def __init__(self):
        self.lemmatizer =WordNetLemmatizer()
        self.stopwords =set(stopwords.words('english'))
    def remove_punctuation(self,text):
        return text.translate(str.maketrans('','',string.punctuation))
    def tokenize(self,text):
        return word_tokenize(text)
    def lemmatize(self,tokens):
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    def remove_stopwords(self,tokens):
        return [token for token in tokens if token not in self.stopwords]
    def preprocess(self,text):
        text = self.remove_punctuation(text)
        text=text.lower()
        tokens = self.tokenize(text)
        tokens = self.lemmatize(tokens)
        # tokens = self.remove_stopwords(tokens)
        return " ".join(tokens)
    
    
class AIPoweredChatbot:
    def __init__(self):
        self.vectorizer = CountVectorizer()
        self.model = MultinomialNB()
        self.pipeline= make_pipeline(self.vectorizer,self.model)
        self.train_data()
    def train_data(self):
        
        training_sentences = [
        "hello", "hi", "hey", "goodbye", "bye", "how are you", "I am fine", "thanks", "thank you",
"what is your name", "who created you", "tell me a joke", "I love you"
    ]

        responses = [
            "Hi there!", "Hi there!", "Hello!", "Goodbye!", "Bye!", "I'm doing great, thanks!", "That's good to hear!",
"You're welcome!", "You're welcome!",
"I'm a chatbot!", "I was created by a developer!",
"Why don't scientists trust atoms? Because they make up everything!", "I love you too!"
    ]

        self.pipeline.fit(training_sentences, responses)
    def chatbot_response(self, user_input):
        return self.pipeline.predict([user_input])[0]    

# basic rule based chatbot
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
            "I'm your friendly chatbot! 🤖 How can I help you?",
            "You can call me ChatBot! 😊 What can I do for you?",
            "I'm a simple rule-based chatbot, here to assist you! 🌟"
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
            "Anytime! 🌟 I'm here whenever you need me."
        ]
    ],

    [
        r"(.*)",
        [
            "Hmm 🤔 I'm not sure I understand. Could you try asking another way?",
            "Sorry! 😅 I didn't quite get that. Could you rephrase your question?",
            "I'm still learning! 🤖 Try asking me something else."
        ]
    ]
]

chatbot = Chat(pairs,reflections)

print("Basic Rule based chatbot")
preprocessor = TextPreprocessing()
ai_bot = AIPoweredChatbot()

print("\n")
print("Chatbot: Hello! How can I help you?")

while True:
    user_input = input("User: ")
    preprocessed_text = preprocessor.preprocess(user_input)

    if user_input.lower() == 'exit':
        print("Chatbot: Goodbye! Have a great day!")
        break

    # response = chatbot_response(preprocessed_text) # basic rule based chatbot
    # response = chatbot.rEspond(preprocessed_text) # rule based chatbot using nltk chat
    response = ai_bot.chatbot_response(preprocessed_text) # AI powered chatbot

    print("Chatbot:", response)