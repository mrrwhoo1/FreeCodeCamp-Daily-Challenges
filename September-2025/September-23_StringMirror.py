"""
String Mirror

Given two strings, determine if the second string is a mirror of the first.

    A string is considered a mirror if it contains the same letters in reverse order.
    Treat uppercase and lowercase letters as distinct.
    Ignore all non-alphabetical characters.
"""


def is_mirror(str1, str2):

    str1 = "".join(filter(str.isalpha, str1))
    str2 = "".join(filter(str.isalpha, str2))
    if str1[::-1] == str2:
        return True 
    return False 

print(is_mirror("Hello World", "dlroW olleH"))
