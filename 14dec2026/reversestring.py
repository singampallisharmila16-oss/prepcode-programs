def reversestring(s):
    if len(s) <=1:
        return s
    return reversestring(s[1:]) + [s[0]]

s=["h","e","l","l","o"]
print(reverseString(s))  