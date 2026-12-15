# This program is Collatz sequence, if a number is even divide it by 2 or if it is odd then multiply it by 3 and add 1
def collatz(number):
    if number % 2 == 0:
        return number // 2
    elif number % 2 == 1:
        return 3 * number + 1


def main():
    while True:
        try:
            number = int(input("Enter number: "))
            if number < 1:
                raise ValueError
            print(number, end = ' ')
            while number != 1:
                number = collatz(number)
                print(number, end = ' ')
            break

        except ValueError:
            print("It is not an integer")

main()