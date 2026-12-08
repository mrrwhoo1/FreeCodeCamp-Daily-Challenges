"""
Longest Word
Given a sentence, return the longest word in the sentence.

Ignore periods (.) when determining word length.
If multiple words are ties for the longest, return the first one that occurs.
"""

def get_longest_word(sentence):

    clear_dot = sentence.replace(".","")
    seperate = clear_dot.split()
    longest = seperate[0]

    for word in seperate:
        if len(word)>len(longest):
            longest=word

    return longest


