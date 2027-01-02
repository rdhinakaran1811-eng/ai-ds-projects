"""
Sentiment Analyzer (Beginner AI / NLP Project)

Classifies a sentence as Positive, Negative, or Neutral using a simple
word-list (lexicon) approach - a first step into Natural Language
Processing (NLP), the AI field behind chatbots and review analysis.

No external libraries needed. Just run:
    python main.py
"""

POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "awesome", "happy", "love",
    "best", "nice", "wonderful", "fantastic", "enjoy", "beautiful",
    "super", "perfect", "fun", "brilliant",
}

NEGATIVE_WORDS = {
    "bad", "worst", "terrible", "awful", "hate", "sad", "poor", "boring",
    "ugly", "horrible", "disappointing", "waste", "annoying", "slow",
    "broken", "useless",
}


def analyze_sentiment(text):
    """Return (label, score) for the given text."""
    words = text.lower().replace(".", " ").replace(",", " ").split()
    score = 0
    for word in words:
        if word in POSITIVE_WORDS:
            score += 1
        elif word in NEGATIVE_WORDS:
            score -= 1

    if score > 0:
        label = "Positive 😊"
    elif score < 0:
        label = "Negative 😞"
    else:
        label = "Neutral 😐"
    return label, score


def main():
    print("=== Sentiment Analyzer ===")
    print("Type a sentence and I will guess its mood.")
    print("Type 'quit' to exit.\n")

    # Demo examples first
    examples = [
        "This movie is amazing and fun",
        "The food was terrible and slow",
        "I went to college today",
    ]
    for sentence in examples:
        label, score = analyze_sentiment(sentence)
        print(f'"{sentence}" -> {label} (score: {score})')

    print()
    while True:
        text = input("Your sentence: ").strip()
        if text.lower() == "quit":
            print("Bye!")
            break
        if not text:
            continue
        label, score = analyze_sentiment(text)
        print(f"Sentiment: {label} (score: {score})\n")


if __name__ == "__main__":
    main()
