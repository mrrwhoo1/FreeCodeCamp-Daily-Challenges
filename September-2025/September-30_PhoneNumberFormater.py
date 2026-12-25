"""
Phone Number Formatter
Given a string of eleven digits, return the string as a phone number in this format: "+D (DDD) DDD-DDDD".
"""

def format_number(number):
    to_str = str(number)
    first = "+"+to_str[0]
    second = " "+"("+to_str[1]+to_str[2]+to_str[3]+")"+" "
    third = to_str[4]+to_str[5]+to_str[6]+"-"+to_str[7]+to_str[8]+to_str[9]+to_str[10]
    final = first+second+third

    return final
    




