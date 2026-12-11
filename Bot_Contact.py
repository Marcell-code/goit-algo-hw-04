
contacts = {}


def main():
    print("Welcome to your bot contact assistant")
    while True:
        user_input = input("Enter a command:").strip()
        cmd, args = parse_input(user_input)
        if cmd == "add":
            print(add_contact(args))
        elif cmd == "change": 
            print(change_contact(args))
        elif cmd == "phone":
            print(show_phone(args))
        elif cmd == "all":
            print(show_all(args))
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
        


def parse_input(user_input):

    parts =  user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def add_contact(args):
    if len(args)==2:
        name = args[0]
        phone = args[1]
        contacts[name] = phone
        return "Contact added"
    else:
        return "Please provide both name and phone number."
    
    

def change_contact(args):
    if len(args)==2:
        name = args[0]
        phone = args[1]
        if name in contacts:
            contacts[name] = phone
            return "Contact updated"
        else:
            return "Contact not found"
    else:
        return "Please provide both name and new phone number."

def show_phone(args):
    if len(args)==1:
        name = args[0]
        if name in contacts:
            return f'{name}: {contacts[name]}'
        else:
             return "Contact not found"
    else:
        return "Please provide a name."

def show_all(args):
    if len(args)==0:
        if contacts:
            return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())
        else:
            return "No contacts found"
    else:
        return "The 'all' command does not take any arguments."

if __name__ == "__main__":
    main()  
