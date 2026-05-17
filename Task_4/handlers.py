def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args
def contact_exists(name,contacts):
    return name in contacts

def is_valid_phone(phone_input):
    valid = ""
    for char in phone_input:
        if char.isdigit():
            valid += char
    
    if len(valid) == 10:
        return valid
    return None

def format_phone(phone):
    return f"+38({phone[0:3]}){phone[3:6]}-{phone[6:8]}-{phone[8:10]}"

def add_contact(args, contacts):
    if len(args)<2:
        return("Error: Please provide both name and phone.")
    name, phone = args
    clean_phone = is_valid_phone(phone)
    
    if clean_phone:
        contacts[name] = clean_phone
        return "Contact added."
    else:
        return "Error: Phone number must contain exactly 10 digits."

def change_contact(args,contacts):
    if len(args)<2:
        return("Error: Please provide both name and phone.")

    name,phone=args
    clean_phone = is_valid_phone(phone)

    if not clean_phone:
        return "Error: Phone number must contain exactly 10 digits."
    
    if contact_exists(name, contacts):
        contacts[name] = clean_phone
        return f"Contact {name} has been updated."
    else:
        return f"Error: Contact {name} hasn't been found."
    
def show_phone(args, contacts):
    if not args:
        return "Error: Please provide a name."
    
    name = args[0]
    
    if contact_exists(name, contacts):
        phone = contacts[name]
        return format_phone(phone)
    else:
        return f"Error: Contact {name} not found."

def show_all(contacts):
    if not contacts:
        return "Contact list is empty."
    
    contact_list = []
    for name, phone in contacts.items():
        contact_list.append(f"{name}: {format_phone(phone)}")
    
    return "\n".join(contact_list)
