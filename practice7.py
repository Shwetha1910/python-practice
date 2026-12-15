try: #This handles the actual program
    x = int(input("What's x? "))
    print(f"x is {x}")

except ValueError: #If the user gives input apart from integer this block gets printed
    print("x is not an integer")

#How to handle NameError by adding else
try:
    x = int(input("What's x ? "))

except ValueError:
    print("x is not an integer")

else:
    print(f"x is {x}") #This gets printed after the first two and here the print is indented properly

#What if we want to prompt the user again and again until the user gives an integer
while True:
    try:
        x = int(input("What's x ? "))

    except ValueError:
        print("x is not an integer")

    else:
        break
print(f"x is {x}")


#Abstraction of getting the input from the user using a function
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            x = int(input("What's x ? "))
            
        except ValueError:
            print("x is not an integer")
        
        else:
            break
    return x

main()


#Making the above code more succint and adding the pass keyword
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            return int(input("What's x ? "))
            
        except ValueError:
            pass #The user doesn't need to know it is not an integer sometimes so you can just pass

main()

