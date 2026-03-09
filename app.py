import streamlit as st
from collections import Counter
import math
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="N-Gram Language Model",
    page_icon="📘",
    layout="wide"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("""
<h1 style='text-align:center;'>📘 N-Gram Language Model</h1>
<h4 style='text-align:center;'>
Probability, Perplexity & Sequence Visualization
</h4>
""", unsafe_allow_html=True)

# --------------------------------------------------
# CUSTOM DATASET
# --------------------------------------------------
corpus = [
    "natural language processing works well",
    "natural language models learn patterns",
    "natural language understanding needs data",
    "natural science research needs data",
    "natural science methods solve problems",
    "language models learn patterns",
    "language processing needs data",
    "language processing works well",
    "models learn useful patterns",
    "science research solves problems"
]

# --------------------------------------------------
# PREPROCESSING
# --------------------------------------------------
processed = []
for sent in corpus:
    processed.append(["<s>"] + sent.lower().split() + ["</s>"])

# --------------------------------------------------
# N-GRAM COUNTS
# --------------------------------------------------
unigram_counts = Counter()
bigram_counts = Counter()
trigram_counts = Counter()
total_words = 0

for s in processed:
    unigram_counts.update(s)
    total_words += len(s)

    for i in range(len(s) - 1):
        bigram_counts[(s[i], s[i+1])] += 1

    for i in range(len(s) - 2):
        trigram_counts[(s[i], s[i+1], s[i+2])] += 1

vocab_size = len(unigram_counts)

# --------------------------------------------------
# LAPLACE SMOOTHING
# --------------------------------------------------
def unigram_prob(w):
    return (unigram_counts[w] + 1) / (total_words + vocab_size)

def bigram_prob(w1, w2):
    return (bigram_counts[(w1, w2)] + 1) / (unigram_counts[w1] + vocab_size)

def trigram_prob(w1, w2, w3):
    return (trigram_counts[(w1, w2, w3)] + 1) / (bigram_counts[(w1, w2)] + vocab_size)

# --------------------------------------------------
# SENTENCE PROBABILITY
# --------------------------------------------------
def sentence_probability(sentence, model):
    words = ["<s>"] + sentence.split() + ["</s>"]
    prob = 1

    if model == "Unigram":
        for w in words:
            prob *= unigram_prob(w)

    elif model == "Bigram":
        for i in range(len(words) - 1):
            prob *= bigram_prob(words[i], words[i+1])

    else:
        for i in range(len(words) - 2):
            prob *= trigram_prob(words[i], words[i+1], words[i+2])

    return prob

# --------------------------------------------------
# PERPLEXITY
# --------------------------------------------------
def perplexity(prob, n):
    return math.exp(-math.log(prob) / n)

# --------------------------------------------------
# SEQUENCE PROBABILITIES FOR ALL MODELS
# --------------------------------------------------
def get_sequence_probs(sentence, model):
    words = sentence.split()
    labels = []
    probs = []

    if model == "Unigram":
        for w in words:
            labels.append(f"P({w})")
            probs.append(unigram_prob(w))

    elif model == "Bigram":
        labels.append(f"P({words[0]})")
        probs.append(unigram_prob(words[0]))

        for i in range(len(words) - 1):
            labels.append(f"P({words[i+1]}|{words[i]})")
            probs.append(bigram_prob(words[i], words[i+1]))

    else:
        labels.append(f"P({words[0]})")
        probs.append(unigram_prob(words[0]))

        labels.append(f"P({words[1]}|{words[0]})")
        probs.append(bigram_prob(words[0], words[1]))

        for i in range(len(words) - 2):
            labels.append(f"P({words[i+2]}|{words[i]} {words[i+1]})")
            probs.append(trigram_prob(words[i], words[i+1], words[i+2]))

    return labels, probs

# --------------------------------------------------
# GRAPH FUNCTION
# --------------------------------------------------
def plot_sequence_graph(labels, probs, title):
    plt.figure(figsize=(10, 4))
    plt.bar(labels, probs)
    plt.ylim(0, 1)
    plt.ylabel("Probability")
    plt.title(title)
    plt.xticks(rotation=30)

    for i, p in enumerate(probs):
        plt.text(i, p + 0.02, round(p, 4), ha="center", va="bottom")

    st.pyplot(plt)

# --------------------------------------------------
# LAYOUT
# --------------------------------------------------
left_col, right_col = st.columns([1, 2])

# LEFT: DATASET
with left_col:
    st.subheader("📂 Custom Dataset")
    for s in corpus:
        st.write("•", s)

# RIGHT: CONTROLS & OUTPUT
with right_col:
    st.subheader("⚙️ Model Configuration")

    model = st.selectbox(
        "Select N-Gram Model",
        ["Unigram", "Bigram", "Trigram"]
    )

    sentence = st.selectbox(
        "Select a sentence",
        corpus
    )

    if st.button("📊 Calculate & Visualize"):
        with st.spinner("Computing probabilities..."):
            prob = sentence_probability(sentence, model)
            perp = perplexity(prob, len(sentence.split()) + 2)
            labels, probs = get_sequence_probs(sentence, model)

        st.subheader("📌 Selected Sentence")
        st.write(sentence)

        st.success(f"📈 Sentence Probability: {prob}")
        st.info(f"📉 Perplexity: {perp}")
        st.caption("Lower perplexity indicates a better language model")

        st.subheader("📊 Sequence Probability Graph")
        plot_sequence_graph(
            labels,
            probs,
            f"{model} Probability Components of the Sentence"
        )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<hr>
<p style='text-align:center;'>
Mini NLP Project | N-Gram Language Model
</p>
""", unsafe_allow_html=True)
