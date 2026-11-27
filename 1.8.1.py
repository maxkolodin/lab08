def word_counts(text):
    text = text.lower()
    words = text.split()
    counts = {}
    punctuation = '.,!?:;'
    for word in words:
        clean_word = word.strip(punctuation)
        if clean_word:
            counts[clean_word] = counts.get(clean_word, 0) + 1
    return counts
def print_sorted_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")
