def input_username():
    name = None

    invalid = {
        "root" : 1,
        "server" : 1,
        "sv" : 1
    }
    
    print("Please type in your username.")
    
    while name == None:
        name = input(">> ")

        if invalid.get(name.lower()) != None:
            print("Your name is invalid.")
            name = None
            continue
        
        if len(name) <= 8 or len(name) >= 20:
            print("Your name is either too short (<= 8 characters) or too long (>= 20 characters).")
            name = None
            continue
        
        if name == None:
            print("Your name can't be None.")

    return name
    
    