"""
Pangram

Given a word or sentence and a string of lowercase letters, determine if the word or sentence uses all the letters from the given set at least once and no other letters.

    Ignore non-alphabetical characters in the word or sentence.
    Ignore letter casing in the word or sentence.


"""

def is_pangram(sentence, letters):


    
    sente = sorted(set(sentence.lower().replace(" ", "").replace("!", "").replace(".","")))
    lette = sorted(set(letters.lower().replace(" ", "").replace("!", "")))

    print(sente)
    print(lette)
    if sente == lette:
        return True
    return False 
    
    
    

