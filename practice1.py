# Program to check a number if it is odd or even
def main():
    num = int(input("Enter the number: "))

    if is_even(num):
        print("Even")
    else:
        print("Odd")

def is_even(x):
    if x % 2 == 0:
        return True
    else:
        return False
main()

