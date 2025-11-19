
to_nine = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

ten_to_twenty = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]

tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]   

bigs = ["hundred", "thousand", "million", "billion"]


def number_to_word(number):
    try:
        if number == 0 :
            return "zero"
        elif number < 10:
            return to_nine[number]
        elif number < 20:
            return ten_to_twenty[number - 10]
        elif number < 100:
            return tens[number // 10] + (" " + to_nine[number % 10] if number % 10 != 0 else "")
        elif number < 1000:
            return to_nine[number // 100] + " " + bigs[0] + (" and " + number_to_word(number % 100) if number % 100 != 0 else "")
        elif number < 10000:
            return to_nine[number // 1000] + " " + bigs[1] + (" " + number_to_word(number % 1000) if number % 1000 != 0 else "")
        elif number < 1000000:
            return number_to_word(number // 1000) + " " + bigs[1] + (" " + number_to_word(number % 1000) if number % 1000 != 0 else "")
        elif number < 1000000000:
            return number_to_word(number // 1000000) + " " + bigs[2] + (" " + number_to_word(number % 1000000) if number % 1000000 != 0 else "")
        elif number < 10000000000:
            return number_to_word(number // 1000000000) + " " + bigs[3] + (" " + number_to_word(number % 1000000000) if number % 1000000000 != 0 else "")
        elif number < 100000000000:
            return number_to_word(number // 1000000000) + " " + bigs[3] + (" " + number_to_word(number % 1000000000) if number % 1000000000 != 0 else "")
        else:
            print("Number out of range. Please enter a number between 0 and 9999.") 

    except ValueError:
        print("Please enter a valid number")


if __name__ == "__main__":
    number = input("please enter number between 0 to 999999 -> ")
    try:
        number = int(number)
        if 0 <= number <= 999999:
            print(f"The word for {number} is: {number_to_word(number)}")
        else:
            print("Number out of range. Please enter a number between 0 and 999999.")
    except ValueError:
        print("Please enter a valid number")