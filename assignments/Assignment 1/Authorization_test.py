def authorization():    # Defines the function to authorize username and password
    username = input("Please type your username:")  # Asks for a username-input
    if username == "Jonas":     # If-statement that executes if the correct username is entered
        password = input(f"Welcome {username}, nice to see you, please type your password:")    # Asks for a password-input
        if password == str("12345678"):     # If-statement that executes if the correct password is entered
            print("Password correct, welcome!")     # Prints a welcome message
        else:
            print("Incorrect password, start over!")
            authorization()
    else:
        print("Incorrect username, try again!")
        authorization()

authorization()     # Calls the authorization function