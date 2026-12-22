"""
Sentence Capitalizer

Given a paragraph, return a new paragraph where the first letter of each sentence is capitalized.

    All other characters should be preserved.
    Sentences can end with a period (.), one or more question marks (?), or one or more exclamation points (!).

"""


def capitalize(paragraph):

    full = paragraph[0].upper() + paragraph[1]

    for i in range(2, len(paragraph)):
        current = paragraph[i]
        prev = paragraph[i - 1]
        prev_prev = paragraph[i - 2]

        if prev_prev == "." and prev == " ":
            current = current.upper()
        if prev in "!?.":
            current = current.upper()
        full += current
    return full
