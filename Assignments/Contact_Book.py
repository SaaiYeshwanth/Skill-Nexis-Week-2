contacts = {}

def add_contact(name, number):
    contacts[name] = number

def search_contact(name):
    return contacts.get(name, False)

def update_contact(name, number):
    if search_contact(name):
        contacts[name] = number
        return True
    return False

def delete_contact(name):
    if search_contact(name):
        del contacts[name]
        return True
    return False

print("-----CONTACT BOOKS-----")
while True:
    print("1.ADD CONTACT\n2.SEARCH CONTACT\n3.UPDATE CONTACT\n4.DELETE CONTACT\n5.EXIT")
    choice = int(input("Enter you choice: "))

    match choice:
        case 1:
            name = input("Enter your Name: ")
            number = int(input("Enter you Phone Number: "))

            add_contact(name, number)
            print("Contact added successfully.")

        case 2:
            name = input("Enter your name to search: ")

            contact = search_contact(name)

            if contact:
                print(f"Contact Found: {contact}")

            else:
                print("Contact not found.")

        case 3:
            name = input("Enter your Name: ")
            number = int(input("Enter the new Phone Number: "))

            if update_contact(name, number):
                print("Updated successfully.")
            else:
                print("Failed to update.")
                print("Try again.")
                
        case 4:
            name = input("Enter the Name to be Deleted: ")

            if delete_contact(name):
                print("Deleted successfully")
            else:
                print("Failed to delete.")
                print("Try again")

        case 5:
            print("Exiting...")
            break

        case _:
            print("Invalid choice.")
            print("Try again")