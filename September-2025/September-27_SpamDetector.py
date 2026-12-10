"""
Spam Detector

Given a phone number in the format "+A (BBB) CCC-DDDD", where each letter represents a digit as follows:

    A represents the country code and can be any number of digits.
    BBB represents the area code and will always be three digits.
    CCC and DDDD represent the local number and will always be three and four digits long, respectively.

Determine if it's a spam number based on the following criteria:

    The country code is greater than 2 digits long or doesn't begin with a zero (0).
    The area code is greater than 900 or less than 200.
    The sum of first three digits of the local number appears within last four digits of the local number.
    The number has the same digit four or more times in a row (ignoring the formatting characters).

"""
def is_spam(number):

    number = number.replace("+","").replace("(","").replace(")","").replace("-"," ").split()
    country_code = number[0]
    area_code = number[1]
    
    local_1 = number[2]
    local_1_sum = int(local_1[0])+int(local_1[1])+int(local_1[2])
    local_2 = number[3]
    
    
    
    if country_code[0] != "0" or len(country_code) > 2:
        return True
    if int(area_code) > 900 or int(area_code) < 200:
        return True
    if str(local_1_sum) in local_2:
        return True
    
    
    full_digits = "".join(number)
    
    for i in full_digits:
        if (i * 4) in full_digits:
            return True

    return False

