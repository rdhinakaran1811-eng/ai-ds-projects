# Sentiment Analyzer 😊😞

A beginner AI / NLP (Natural Language Processing) project in Python.
It reads a sentence and classifies it as **Positive**, **Negative**, or **Neutral**.

## How it works

1. The sentence is split into words.
2. Each word is checked against a positive word list and a negative word list.
3. Positive words add `+1`, negative words add `-1` to the score.
4. Final score decides the sentiment:
   - Score > 0 → Positive 😊
   - Score < 0 → Negative 😞
   - Score = 0 → Neutral 😐

This word-list method is called a **lexicon-based approach** — one of the
first techniques used in sentiment analysis, which powers things like
product review analysis and social media monitoring.

## How to run

No libraries to install. Just run:

```bash
python main.py
```

Then type any sentence, for example:

```text
Your sentence: This class is great and fun
Sentiment: Positive 😊 (score: 2)
```

Type `quit` to exit.

## What I learned

- Basics of NLP: text cleaning and tokenization (splitting into words)
- Lexicon-based sentiment analysis
- Python sets, loops, and functions

## Future improvements

- Handle negation ("not good" should be negative)
- Use a bigger sentiment word list
- Train a Machine Learning model (e.g. Naive Bayes) on labelled reviews
