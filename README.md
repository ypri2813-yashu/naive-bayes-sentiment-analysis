# Naive Bayes Sentiment Analysis from Scratch 🧠

A beginner-friendly Natural Language Processing (NLP) project that implements **Sentiment Analysis using the Naive Bayes algorithm from scratch**, using only basic Python.

The goal of this project is to understand how a machine learning classifier works internally without depending on pre-built machine learning or NLP libraries.

## 🎯 Project Objective

Build a simple sentiment classifier that predicts whether an input sentence expresses a **Positive or Negative** sentiment based on word frequencies and probability calculations.

## ⚙️ Concepts Implemented

- Basic text preprocessing
- Vocabulary creation using Python sets
- Word frequency calculation
- Positive and negative class probabilities
- Prior probability
- Conditional probability
- Laplace smoothing
- Naive Bayes classification
- Probability multiplication for prediction

## 🧮 Algorithm

This project uses Multinomial Naive Bayes.

**Prior Probability**

P(Class) = Number of sentences in a class / Total sentences

**Conditional Probability with Laplace Smoothing**

P(word | Class) = (Word Count + 1) / (Total Words in Class + Vocabulary Size)

**Classification**

The model calculates a score for each sentiment class by multiplying its prior probability with the conditional probabilities of the input words.

The class with the highest score becomes the predicted sentiment.

## 🛠️ Technologies Used

- Python
- Basic Python data structures (Dictionaries, Sets, Tuples)
- Mathematical probability calculations

No external NLP or machine learning libraries are used.

## 📂 Project Structure

```text
naive-bayes-sentiment-analysis/
│
├── sentiment_analysis.py
└── README.md
```

## 🚀 How to Run

1. Clone this repository.
2. Open the project folder.
3. Run the Python file:

```bash
python sentiment_analysis.py
```

4. Enter a sentence when prompted.
5. View the predicted sentiment.

## 📌 Current Limitations

- Uses a small manually created dataset.
- Supports only Positive and Negative sentiment classes.
- Uses a basic whitespace-based tokenization approach.
- Does not yet handle negation and word context effectively.

## 🌱 Future Improvements

- Add a Neutral sentiment class.
- Expand the training dataset.
- Improve text preprocessing.
- Evaluate the classifier using accuracy, precision, recall and F1-score.
- Implement log probabilities to avoid numerical underflow.

## 💡 Learning Outcome

This project helped me understand how Naive Bayes performs text classification using probability, word frequencies and Laplace smoothing, rather than relying on pre-built machine learning libraries.

**Built as part of my journey into understanding NLP and Machine Learning from the fundamentals.**