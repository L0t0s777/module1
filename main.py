def check_number(num):
    return num.isdigit() and len(num) == 12


def GetNumber():
    while True:
        number = input("enter number: ").strip()

        if check_number(number):
            return number

        print("incorrect number!")


def check_email(email):
    return "@" in email and "." in email.split("@")[-1]


def GetEmail():
    while True:
        email = input("enter email: ").strip()

        if check_email(email):
            return email

        print("incorrect email!")


def GetName():
    while True:
        name = input("enter name: ").strip()

        if name:
            return name

        print("name cannot be empty!")


def add():
    name = GetName()
    number = GetNumber()
    email = GetEmail()

    with open("contacts.txt", "a", encoding="utf-8") as file:
        file.write(f"{name} || {email} || {number}\n")


def find_contact():
    while True:
        word = input("enter name/phone number: ").strip()

        if word:
            break

        print("search cannot be empty!")

    found = []

    try:
        with open("contacts.txt", "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                parts = line.rstrip("\n").split(" || ")

                if len(parts) != 3:
                    continue

                name, email, number = parts

                if word.lower() in name.lower() or word in number:
                    found.append((line_number, line.rstrip("\n")))

    except FileNotFoundError:
        pass

    if found:
        return found

    print("contact doesn't exist, please try again")
    return []


def check_answer():
    while True:
        answer = input("y - yes, n - no: ").lower().strip()

        if answer == "y":
            return True
        elif answer == "n":
            return False

        print("incorrect answer!")


def delete_contact(found, action):
    print("Found contacts:")

    for i, (line_number, contact) in enumerate(found, start=1):
        print(f"{i}. {contact}")

    while True:
        choice = input(f"Enter numbers to {action} or 'all': ").strip().lower()

        if choice == "all" and action == "Delete":
            selected = set(range(1, len(found) + 1))
            break

        parts = choice.split()

        if not parts or not all(part.isdigit() for part in parts):
            print("incorrect input!")
            continue

        numbers = [int(part) for part in parts]

        if any(n < 1 or n > len(found) for n in numbers):
            print("contact number doesn't exist!")
            continue

        selected = set(numbers)
        break

    print(f"{action} selected contact?")

    if not check_answer():
        print(f"{action} cancelled!")
        return False

    lines_to_delete = {
        found[i - 1][0] for i in selected
    }

    with open("contacts.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    with open("contacts.txt", "w", encoding="utf-8") as file:
        for line_number, line in enumerate(lines, start=1):
            if line_number not in lines_to_delete:
                file.write(line)

    return True


def update_contact(found):
    print("Found contacts:")

    for i, (line_number, contact) in enumerate(found, start=1):
        print(f"{i}. {contact}")

    while True:
        choice = input("Enter the number of the contact to update: ").strip()

        if not choice.isdigit():
            print("incorrect input!")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(found):
            print("contact number doesn't exist!")
            continue

        break

    print("Enter new contact data:")

    name = GetName()
    number = GetNumber()
    email = GetEmail()

    print("Update selected contact?")

    if not check_answer():
        print("Update cancelled!")
        return False

    line_to_update = found[choice - 1][0]

    with open("contacts.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    lines[line_to_update - 1] = f"{name} || {email} || {number}\n"

    with open("contacts.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)

    return True


def view_contacts():
    try:
        with open("contacts.txt", "r", encoding="utf-8") as file:
            contacts = file.readlines()

    except FileNotFoundError:
        print("No contacts found!")
        return

    if not contacts:
        print("No contacts found!")
        return

    contacts.sort(key=lambda line: line.split(" || ")[0].lower())

    for contact in contacts:
        print(contact.rstrip("\n"))


while True:

    print(
        "Select an action:\n"
        "1. add contact\n"
        "2. find contact\n"
        "3. delete contact\n"
        "4. update contact\n"
        "5. view contacts\n"
        "6. exit\n"
    )

    num = input("enter number: ")

    if num == "1":
        add()
        print("successfully added!")

    elif num == "2":
        founded = find_contact()

        for contact in founded:
            print(contact[1])

    elif num == "3":
        founded = find_contact()

        if founded:
            if delete_contact(founded, "Delete"):
                print("Contacts deleted!")

    elif num == "4":
        founded = find_contact()

        if founded:
            if update_contact(founded):
                print("Contacts updated!")

    elif num == "5":
        view_contacts()

    elif num == "6":
        print("bye!")
        break

    else:
        print("unknown action! please enter number from 1 to 6")