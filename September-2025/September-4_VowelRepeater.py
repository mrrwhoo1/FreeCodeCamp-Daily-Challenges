def repeat_vowels(string):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    result = ""

    for char in string:
        if char in vowels:
            vowel_count += 1

            result += char

            result += char.lower() * (vowel_count - 1)
        else:
            result += char

    return result
