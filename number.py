def is_even(number):
    return number % 2 == 0


if __name__ == "__main__":
    numb = 10

    if is_even(numb):
        print("The number is Even")
    else:
        print("The number is Odd")