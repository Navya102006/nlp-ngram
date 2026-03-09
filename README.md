# N-Gram Language Model with Probability & Perplexity Visualization

## Overview
This project implements a statistical **N-Gram Language Model** to analyze sentence probabilities and evaluate model performance using **perplexity**.

The application provides an **interactive interface built with Streamlit** to visualize how **Unigram, Bigram, and Trigram models** compute probabilities for word sequences.

The project demonstrates important **Natural Language Processing (NLP)** concepts such as:

- Language Modeling
- Conditional Probability Estimation
- Laplace Smoothing
- Perplexity Evaluation
- Visualization of Probability Distributions

---

## Features

- Implementation of **Unigram, Bigram, and Trigram models**
- **Laplace smoothing** to handle zero probability problems
- Calculation of **sentence probability**
- Computation of **perplexity for model evaluation**
- **Interactive Streamlit interface**
- **Graph visualization of probability components** using Matplotlib
- Custom dataset for understanding language patterns

---

## Dataset

A small **custom corpus of 10 sentences** was used to demonstrate how N-gram models compute probabilities.

### Example Sentences


natural language processing works well

natural language models learn patterns

natural language understanding needs data

natural science research needs data

natural science methods solve problems

language models learn patterns

language processing needs data

language processing works well

models learn useful patterns

science research solves problems


Using a **controlled dataset** allows easy interpretation of probability distributions and sequence relationships.

---

## Methodology

### Preprocessing

The preprocessing steps include:

- Converting sentences to lowercase
- Tokenizing sentences into words
- Adding sentence boundary tokens `<s>` and `</s>`



---

## N-Gram Models

### Unigram Model

Calculates the probability of a word independently.


P(w) = (count(w) + 1) / (N + V)


Where:

- **N** = total number of words  
- **V** = vocabulary size

---

### Bigram Model

Calculates probability based on the previous word.


P(w_i | w_(i-1)) = (count(w_(i-1), w_i) + 1) / (count(w_(i-1)) + V)


---

### Trigram Model

Uses two previous words as context.


P(w_i | w_(i-2), w_(i-1))


---

## Laplace Smoothing

Laplace smoothing is applied to avoid **zero probability problems** when unseen word combinations appear.


P = (count + 1) / (total + vocabulary)


---

## Perplexity

Perplexity measures how well the language model predicts a sentence.


Perplexity = exp( - log(P) / N )


Lower perplexity indicates a **better language model**.

---

## Visualization

The application generates graphs showing the **probability components of each word sequence**.

Visualization includes:

- Unigram probability distribution
- Bigram conditional probabilities
- Trigram contextual probabilities


---

## Technologies Used

- Python
- Streamlit
- Matplotlib
- Collections (Counter)
- Math Library

---

## How to Run the Project

### Clone the repository


git clone https://github.com/yourusername/ngram-language-model.git


### Navigate to the project folder


cd ngram-language-model


### Install dependencies


pip install -r requirements.txt


### Run the application


streamlit run app.py


---

## Applications

This project demonstrates the foundation of many NLP systems such as:

- Text prediction
- Auto-complete systems
- Speech recognition
- Machine translation
- Chatbots

---

## Future Improvements

- Train models on larger corpora
- Implement advanced smoothing techniques (Kneser-Ney)
- Add neural language models
- Support next-word prediction

---

## Author

**Naga Lakshmi Velagala**  
B.Tech – Computer Science & Engineering
