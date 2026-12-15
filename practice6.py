#words = ["I", "love", "Python"]

#for word in words:
     #print(word, end = " ")



#words = ["I", "love", "Python"]
#result = " "

#for word in words:
     #result = result + word + " "
#print(result)

x = 5

def update_val():
    if x > 3:
        return x * 2
    x = 2
    return x

print(update_val())