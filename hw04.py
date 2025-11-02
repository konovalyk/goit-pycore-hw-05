# decorator для обробки помилок введення користувача
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "This contact does not exist."
        except IndexError:
            return "Error: Please provide contact name. Usage: phone <name>"
       
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact(args, contacts):
    name, phone = args  # ValueError автоматично, якщо недостатньо аргументів
    contacts[name] = phone
    return f"Contact '{name}' added."

@input_error
def change_contact(args, contacts):
    name, phone = args  # ValueError автоматично
    _ = contacts[name]  # KeyError автоматично, якщо контакт не існує (читання)
    contacts[name] = phone
    return f"Contact '{name}' updated."

@input_error
def show_phone(args, contacts):
    name = args[0]  # IndexError автоматично, якщо список порожній
    return f"{name}: {contacts[name]}"  # KeyError автоматично, якщо контакт не існує


def show_all_contacts(contacts):
    if not contacts:
        return "No contacts found."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())
def main():
    contacts = {}
    print("Welcome to the assistant bot!\nType 'help' for available commands.")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "help":
            print("Available commands:\n"
                  "add <name> <phone> - Add a new contact\n"
                  "change <name> <phone> - Change an existing contact's phone number\n"
                  "phone <name> - Show the phone number of a contact\n"
                  "all - Show all contacts\n"
                  "help - Show this help message\n"
                  "close/exit - Exit the program")
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()