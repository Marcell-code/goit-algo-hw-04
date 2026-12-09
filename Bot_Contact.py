
contacts = {}


def main():
    print("Welcome to your bot contact assistant")
    while True:
        user_input = input("Enter a command:").strip()
        cmd, args = parse_input(user_input)

        if choice(cmd, args):
            break

def parse_input(user_input):

    parts =  user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def add_contact(name, phone):
    contacts[name] = phone
    print("Contact added")

def change_contact(name, phone):
    if name in contacts:
        contacts[name] = phone
        print("Contact changed")
    else:
        print("Contact not found")

def show_phone(name):
    if name in contacts:
        print(f'{name}: {contacts[name]}')
    else:
        print("Contact not found")    

def show_all():
    if contacts:
        for name, phone in contacts.items():
            print(f'{name}: {phone}')
    else:
        print("No contacts found")

def choice(cmd, args):
    if cmd == "add":
        if len(args)==2:
            name = args[0]
            phone = args[1]
            add_contact(name, phone)
        else:
            print("Please provide both name and phone number.")
    elif cmd == "change":
        if len(args)==2:
            name = args[0]
            phone = args[1]
            change_contact(name, phone) 
        else:
            print("Please provide both name and new phone number.")
    elif cmd == "phone":
        if len(args)==1:
            name = args[0]
            show_phone(name)  
        else:
            print("please provide a name.")  
    elif cmd == "show all":
        if len(args)==0:
            show_all()
        else:
            print("The 'show all' command does not take any arguments.")
    elif cmd == "hello":
        if len(args)==0:
            print("How can I help you?")
        else:
            print("The 'hello' command does not take any arguments.")
    elif cmd in ["exit", "close"]:
        print("Goodbye!")
        return True
    else:
        print("Wrong command. Please try again.")
    return False

if __name__ == "__main__":
    main()