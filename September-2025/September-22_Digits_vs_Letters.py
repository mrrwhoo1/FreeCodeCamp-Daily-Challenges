"""
Digits vs Letters

Given a string, return "digits" if the string has more digits than letters, "letters" if it has more letters than digits, and "tie" if it has the same amount of digits and letters.

    Digits consist of 0-9.
    Letters consist of a-z in upper or lower case.
    Ignore any other characters.

"""

def digits_or_letters(s):

    letters = list("".join(filter(str.isalpha, s)))
    nums = list("".join(filter(str.isdigit, s)))


    if len(letters) > len(nums):
        return "letters"
    elif len(nums) > len(letters):
        return "digits"
    else:
        return "tie"

