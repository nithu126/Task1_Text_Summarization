import string
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize


def summarize_text(text):

    stop_words = set(stopwords.words("english"))

    words = word_tokenize(text)

    word_frequencies = {}

    # Calculate word frequencies
    for word in words:
        word = word.lower()

        if word not in stop_words and word not in string.punctuation:
            word_frequencies[word] = word_frequencies.get(word, 0) + 1

    if not word_frequencies:
        return "No summary could be generated."

    # Normalize frequencies
    max_frequency = max(word_frequencies.values())

    for word in word_frequencies:
        word_frequencies[word] /= max_frequency

    # Tokenize into sentences
    sentences = sent_tokenize(text)

    sentence_scores = {}

    # Score each sentence
    for sentence in sentences:

        # Ignore very short headings/titles
        if len(sentence.split()) < 4:
            continue

        for word in word_tokenize(sentence.lower()):

            if word in word_frequencies:
                sentence_scores[sentence] = (
                    sentence_scores.get(sentence, 0)
                    + word_frequencies[word]
                )

    # Select top 5 important sentences
    top_sentences = sorted(
        sentence_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    # Preserve original order
    selected_sentences = [sentence for sentence, score in top_sentences]

    summary = " ".join(selected_sentences)

    return summary


# Read article from file
with open("sample_article.txt", "r", encoding="utf-8") as file:
    article = file.read()

print("\n" + "=" * 60)
print("ORIGINAL ARTICLE")
print("=" * 60)

print(article[:1000] + "...\n")

summary = summarize_text(article)

print("=" * 60)
print("SUMMARY")
print("=" * 60)

print(summary)