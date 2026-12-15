# Program that returns the larger of the two numbers

def main():
    val1 = int(input("Enter the first number: "))
    val2 = int(input("Enter the second number: "))
    is_large(val1, val2)


def is_large(num1, num2):
    if num1 > num2:
        print("First number is greater")
    else:
        print("Second number is greater")

main()