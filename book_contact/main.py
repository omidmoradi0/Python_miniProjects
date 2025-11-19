
from src.contact_book import ContactBook


if __name__ == "__main__":
    my_contact = ContactBook()
    print("Welcome to the Contact Book!")
    while True:
        print("-"*30)
        print("Menu:")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Remove Contact")
        print("4. View All Contacts")
        print("5. Exit")
        choice = input("enter number: ")

        if choice == '1':
            print("Add Contact")
            name = input("Enter Name: ")
            phoneNumber = input("Enter Phone Number: ")
            my_contact.add_contact(name, phoneNumber)

        elif choice == '2':
            print("update contact")
            name = input("Enter name: ")
            phoneNumber = input("new phone number : ")
            my_contact.update_contact(name , phoneNumber)

        elif choice == '3':
            print("remove contact")
            name = input("Enter name: ")
            my_contact.remove_contact(name)

        elif choice == '4':
            print("view All")
            my_contact.print_all()

        elif choice == '5':
            break

        else:
            print("invalid input.")

    


