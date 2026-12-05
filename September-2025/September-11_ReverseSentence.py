"""
Reverse Sentence 
Given a string of words, return a new string with the words in reverse order. For example, the first word should be at the end of the returned string
In the given string, words can be separated by one or more spaces.• The returned string should only have one space between words.

"""
def reverse_sentence(sentence):
    new_list = [ ]
    for i in sentence.split():
        new_list.append(i)
        
        
    return " ".join(new_list[::-1])
