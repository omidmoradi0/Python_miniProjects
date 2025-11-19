def main():
    try:
        number = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid integer.")
        return
    check_repeats = set()

    while number != 1 and number not in check_repeats:
        check_repeats.add(number)
        number = sum([int(digit)**2 for digit in str(number)])
        print(number)

    if number == 1:
        print("Happy number!")
    else:
        print("Not a happy number.")


if __name__ == "__main__":
    main()