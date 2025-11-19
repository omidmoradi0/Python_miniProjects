
class ContactBook:


    def __init__(self):
        self.contacts = {}
    
    def add_contact(self, name , phoneNumber):
        if name not in self.contacts:
            self.contacts[name] = phoneNumber
        else:
            print("Contact already exists.")
    
    def update_contact(self,name,phoneNumber):
        self.contacts[name] = phoneNumber

    def remove_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
        else:
            print("sorry, contact not found")

    def print_all(self):
        for name,phoneNumber in self.contacts.items():
            print(f"Name: {name}, Phone Number: {phoneNumber}")

