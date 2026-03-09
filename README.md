N-Gram Language Model with Probability & Perplexity Visualization
Overview

This project implements a statistical N-Gram language model to analyze sentence probabilities and evaluate model performance using perplexity.
The application provides an interactive interface built with Streamlit to visualize how unigram, bigram, and trigram models compute probabilities for word sequences.

The project demonstrates the core concepts of Natural Language Processing (NLP) including:

Language modeling

Conditional probability estimation

Laplace smoothing

Perplexity evaluation

Visualization of probability distributions

Features

Implementation of Unigram, Bigram, and Trigram models

Laplace smoothing to handle zero-probability problems

Calculation of sentence probability

Computation of perplexity for model evaluation

Interactive Streamlit interface

Graph visualization of probability components using Matplotlib

Custom corpus for understanding language patterns

Dataset

A small custom corpus of 10 sentences was used to clearly demonstrate how N-gram models compute probabilities.

Example sentences:

natural language processing works well
natural language models learn patterns
natural language understanding needs data
natural science research needs data
language models learn patterns

Using a controlled corpus allows easy interpretation of probability distributions and sequence relationships.

Methodology
Preprocessing

Convert sentences to lowercase

Tokenize sentences into words

Add sentence boundary tokens <s> and </s>

Example:

<s> natural language processing works well </s>
N-Gram Models
Unigram Model

Calculates probability of a word independently.

𝑃
(
𝑤
)
=
𝑐
𝑜
𝑢
𝑛
𝑡
(
𝑤
)
+
1
𝑁
+
𝑉
P(w)=
N+V
count(w)+1
	​


Where
N = total words
V = vocabulary size

Bigram Model

Calculates probability based on the previous word.

𝑃
(
𝑤
𝑖
∣
𝑤
𝑖
−
1
)
=
𝑐
𝑜
𝑢
𝑛
𝑡
(
𝑤
𝑖
−
1
,
𝑤
𝑖
)
+
1
𝑐
𝑜
𝑢
𝑛
𝑡
(
𝑤
𝑖
−
1
)
+
𝑉
P(w
i
	​

∣w
i−1
	​

)=
count(w
i−1
	​

)+V
count(w
i−1
	​

,w
i
	​

)+1
	​

Trigram Model

Uses two previous words as context.

𝑃
(
𝑤
𝑖
∣
𝑤
𝑖
−
2
,
𝑤
𝑖
−
1
)
P(w
i
	​

∣w
i−2
	​

,w
i−1
	​

)
Laplace Smoothing

Laplace smoothing was applied to avoid zero probability issues when unseen word combinations appear.

𝑃
=
𝑐
𝑜
𝑢
𝑛
𝑡
+
1
𝑡
𝑜
𝑡
𝑎
𝑙
+
𝑣
𝑜
𝑐
𝑎
𝑏
𝑢
𝑙
𝑎
𝑟
𝑦
P=
total+vocabulary
count+1
	​

Perplexity

Perplexity measures how well the language model predicts a sentence.

𝑃
𝑒
𝑟
𝑝
𝑙
𝑒
𝑥
𝑖
𝑡
𝑦
=
𝑒
−
log
⁡
(
𝑃
)
𝑁
Perplexity=e
−
N
log(P)
	​


Lower perplexity indicates a better language model.

Visualization

The system generates graphs showing the probability components of each word sequence.

Example visualization includes:

Probability of each unigram

Conditional probabilities in bigram model

Context-based probabilities in trigram model

Screenshots
Application Interface

Probability Visualization

Perplexity Output

Technologies Used

Python

Streamlit

Matplotlib

Collections (Counter)

Math library

How to Run the Project
1. Clone the repository
git clone https://github.com/yourusername/ngram-language-model.git
2. Navigate to the project folder
cd ngram-language-model
3. Install dependencies
pip install -r requirements.txt
4. Run the application
streamlit run app.py
Applications

This project demonstrates the foundation of many NLP systems such as:

Text prediction

Auto-complete systems

Speech recognition

Machine translation

Chatbots

Future Improvements

Train models on larger corpora

Implement Kneser-Ney smoothing

Add neural language models

Support next-word prediction

Author

Naga Lakshmi Velagala
B.Tech – Computer Science and Engineering
