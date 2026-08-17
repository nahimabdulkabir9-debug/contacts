import json
try:
    file = open("contacts.json", "r")
    contacts = json.load(file)
    file.close()
except:
    contacts = []

def add_contact(lists , name , number , email):
    new_contact={"name": name, "number":number, "email": email}
    lists.append(new_contact)
    save_contact(lists)
def save_contact(lists):
    file = open("contacts.json", "w")
    json.dump(lists,file)
    file.close()
def display_contact(lists):
    for lis in lists:
        print(lis)
def search_contact(lists, name):
    for lis in lists:
        if lis.get("name") == name:
            return lis
    return "Contact not found"
def delete_contact(lists,name):
    for lis in lists:
        if lis.get("name") == name:
            lists.remove(lis)
            save_contact(lists)
            return "Deleted succesfully"
    return "Contact not found"
def update_contact(lists,name,number,email):
    for lis in lists:
        if lis.get("name") == name:
            lis["number"] = number
            lis["email"] = email
            save_contact(lists)
            return "updated succesfully"
    return "contact not found"

while True:
    print("1.Add contact")
    print("2.View contact")
    print("3.Search")
    print("4.Delete contact")
    print("5.Update contact")
    print("6.Exit")
    choice = input("What do you want to do :")
    
    if choice == "1":
        name=input("Enter name :")
        number=input("Enter number :")
        email=input("Enter email :")
        add_contact(contacts,name,number,email)
    elif choice =="2":
        display_contact(contacts)

    elif choice =="3":
        name =input("Enter the name of the contact")
        result = search_contact(contacts,name)
        print(result)
    elif choice == "4":
        name = input("Enter the name of the contact you want to delete :")
        result = delete_contact(contacts, name)
        print (result)
    elif choice == "5":
        name = input("Enter the name of the contact you want update :")
        number = input("Enter new number :")
        email = input("Enter new email :")
        result = update_contact(contacts, name, number, email)
        print(result)
    elif choice == "6":
        print("closed contact book")
        break