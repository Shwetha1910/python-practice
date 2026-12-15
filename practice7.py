# A program that gets string values from user and gives it back as a sentence
values = list(input().split())

def spam(convert):
    if len(convert) <= 2:
        return ' and '.join(convert)
    return ', '.join(convert[:-1]) + ', and ' + convert[-1]

print(spam(values))

