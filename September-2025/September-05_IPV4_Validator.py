"""
IPv4 Validator

Given a string, determine if it is a valid IPv4 Address. A valid IPv4 address consists of four integer numbers separated by dots (.). Each number must satisfy the following conditions:

    It is between 0 and 255 inclusive.
    It does not have leading zeros (e.g. 0 is allowed, 01 is not).
    Only numeric characters are allowed.

"""

def is_valid_ipv4(ipv4):

    if not ipv4:
        return False
    sep = ipv4.split(".")
    if len(sep) != 4:
        return False
    for num in sep:
        if not num.isdigit():
            return False
        if int(num) < 0 or int(num) > 255:
            return False
        if len(num) > 1 and num[0] == '0':
            return False
    return True

