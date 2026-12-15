# Program to check an age from the user and tell if it is minor, adult or senior

def main():
    age = int(input("Enter the age: "))
    age_range(age)

def age_range(x):
    if x <= 17:
        print("Minor")
    elif x <= 59:
        print("Adult")
    else:
        print("Senior")

main()
