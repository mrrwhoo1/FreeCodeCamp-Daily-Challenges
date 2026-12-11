"""
Word Frequency
Given a paragraph, return an array of the three most frequently occurring words.

Words in the paragraph will be separated by spaces.
Ignore case in the given paragraph. For example, treat Hello and hello as the same word.
Ignore punctuation in the given paragraph. Punctuation consists of commas (,), periods (.), and exclamation points (!).
The returned array should have all lowercase words.
The returned array should be in descending order with the most frequently occurring word first.
"""

def get_words(paragraph):
    words = paragraph.lower().split()
    frequency = {}
    for word in words:
        word = word.strip(",.!")

        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1
    sorted_words = sorted(frequency, key=frequency.get, reverse=True)

    return sorted_words[:3]
