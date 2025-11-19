def get_number(start ,end):

    number = input(f"plz enter number between {start} to {end} : ")
    
    try:
        number = int(number)
        if number <= end and number >= start:
            return number
        else:
            print("invalid number, try again")
    except ValueError:
        print("invalid type , please enter an integer")
