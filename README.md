# 🤖 Python NLP Chatbot

A beginner-friendly Python chatbot project that demonstrates **NLP text preprocessing, rule-based chatbots, NLTK pattern matching, and machine-learning-based intent classification**.

The project is built step by step to understand how chatbot systems process user input and generate responses.

## 📌 Project Overview

This project contains these main sections:

1. **Text Preprocessing**
2. **Basic Rule-Based Chatbot**
3. **NLTK Rule-Based Chatbot**
4. **AI / Machine Learning Chatbot**

---

## 🛠️ Technologies Used

- Python
- NLTK
- Scikit-learn
- NumPy

### Main Python Libraries

```text
nltk
scikit-learn
numpy
```

---

# 1. 📝 Text Preprocessing

Text preprocessing prepares user input before it is used by the chatbot.

### Techniques Used

- Punctuation removal
- Lowercase conversion
- Tokenization
- Lemmatization
- Stopword removal

### Flow

```text
Raw Text
   ↓
Remove Punctuation
   ↓
Convert to Lowercase
   ↓
Tokenization
   ↓
Lemmatization
   ↓
Stopword Removal
   ↓
Processed Text
```

### Example

```text
Input:
"Hello, How are you doing today?"

Processed:
"hello how are you doing today"
```

---

# 2. 🤖 Basic Rule-Based Chatbot

The basic chatbot uses simple Python `if`, `elif`, and `else` conditions.

### Flow

```text
User Input
    ↓
Convert to Lowercase
    ↓
Check Conditions
    ↓
Matching Rule
    ↓
Predefined Response
```

### Example

```text
User: hello

Chatbot: Hello! How can I help you?
```

The chatbot checks whether specific words or phrases are present in the user's input.

---

# 3. 💬 NLTK Rule-Based Chatbot

The NLTK chatbot uses:

```python
from nltk.chat.util import Chat, reflections
```

It uses patterns and predefined responses.

### Flow

```text
User Input
    ↓
Pattern Matching
    ↓
Regex Pattern
    ↓
Matching Pattern
    ↓
Predefined Response
```

### Example Pattern

```python
r"hi|hello|hey"
```

This can match:

```text
hi
hello
hey
```

Another pattern:

```python
r"(.*)your name"
```

This can match sentences containing:

```text
your name
what is your name
can I know your name
```

Multiple responses can be provided for the same pattern.

---

# 4. 🧠 AI / Machine Learning Chatbot

The machine-learning chatbot uses:

- `CountVectorizer`
- `MultinomialNB`
- `make_pipeline`

### Training Flow

```text
Training Sentences
        ↓
CountVectorizer
        ↓
Numerical Features
        ↓
Multinomial Naive Bayes
        ↓
Trained Model
```

### Prediction Flow

```text
User Input
    ↓
Text Preprocessing
    ↓
CountVectorizer
    ↓
Trained ML Model
    ↓
Intent Prediction
    ↓
Response
```

### Main Components

#### CountVectorizer

Converts text into numerical features that can be processed by the machine-learning model.

#### Multinomial Naive Bayes

Classifies the user's input based on the patterns learned from the training data.

#### Pipeline

Connects the vectorizer and machine-learning model:

```text
User Text
   ↓
CountVectorizer
   ↓
MultinomialNB
   ↓
Prediction
```

---

# 🔄 Overall Project Flow

```text
                 USER INPUT
                      ↓
             TEXT PREPROCESSING
                      ↓
          ┌───────────┼───────────┐
          ↓           ↓           ↓
     BASIC RULE     NLTK       ML CHATBOT
      BASED       CHATBOT      CHATBOT
          ↓           ↓           ↓
          └───────────┼───────────┘
                      ↓
                 CHATBOT RESPONSE
```

---

# 📂 Project Structure

```text
python-nlp-chatbot/
│
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

> The virtual environment (`env/` or `.venv/`) should not be uploaded to GitHub.

---

# ⚙️ How to Run

## 1. Clone the Repository

```bash
git clone https://github.com/Aurenox/python-nlp-chatbot.git
```

Go to the project directory:

```bash
cd python-nlp-chatbot
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv env
```

Activate it:

```bash
env\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Download NLTK Resources

Open Python:

```bash
python
```

Then run:

```python
import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("wordnet")
nltk.download("stopwords")
```

Exit Python:

```python
exit()
```

## 5. Run the Chatbot

```bash
python chatbot.py
```

To exit the chatbot:

```text
exit
```

---

# 📦 Requirements

The required Python packages are listed in:

```text
requirements.txt
```

To generate the file again:

```bash
pip freeze > requirements.txt
```

---

# 🎯 Learning Progression

This project demonstrates the progression from simple chatbot logic to machine learning:

```text
NLP Basics
    ↓
Text Preprocessing
    ↓
Basic Rule-Based Chatbot
    ↓
NLTK Rule-Based Chatbot
    ↓
Machine Learning
    ↓
Intent Classification
```

---

# 🚀 Future Improvements

Possible improvements for the project:

- Add more training sentences
- Add more intents
- Improve intent classification
- Add a graphical user interface
- Add a web interface
- Add conversation history
- Connect the chatbot to a database

---

## 👨‍💻 Author

**SAURAV B**

GitHub: https://github.com/Aurenox
