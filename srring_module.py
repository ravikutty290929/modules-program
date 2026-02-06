def reverse_string(s):
    return s[::-1]
def count_vowels(s):
    vowels="aeiouAEIOU"
    count=0
    for c in s:
        if c in vowels:
            count+=1
            return count
def to_upper(s):
    return  s.upper()
