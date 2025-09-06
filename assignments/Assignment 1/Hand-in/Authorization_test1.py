correctUsername = "Jonas"       # A variable to store the correct username
correctPassword = "12345678"    # A variable to store the correct password

def usernameAuthorization():
    """ This function handles authorization of the username.
    Firstly, it asks for an input to set as the variable 'username'.
    Then, if 'username' is equal to 'correctUsername', a welcome messsage is printed and the function passwordAuthorization() is called.
    If not, an error message is printed and the function usernameAuthorization() is called in order to repeat the process until the correct username is entered.
    """
    username= input("Please type your username ('quit' to exit): ")
    if username == correctUsername:
        print(f"Welcome, {username}, nice to see you")
        passwordAuthorization()
    elif username == 'quit':
        quit()
    else:
        print("Incorrect username, please try again!")
        usernameAuthorization()

def passwordAuthorization():
    """ This function handles the initial authorization of the password.
    Firstly, it asks the user for an input to set as the variable 'password'.
    Then, if 'password' is equal to 'correctPassword', a welcome message is printed.
    If not, an error message is printed and the function passwordAuthorization() is called to repeat the process until the correct password is entered.
    """
    password= input("Please type your password (or type 'back' to go back or 'quit' to exit): ")
    if password == correctPassword:
        print("Password correct, access granted!")
    elif password == 'back':
        usernameAuthorization()
    elif password == 'quit':
        quit()
    else:
        print("Incorrect password, please try again!")
        passwordAuthorization()

usernameAuthorization()     # Calls the usernameAuthorization()
while True:
    userCommand = input("Now that you're in, type 'quit' to exit: ")
    if userCommand == 'quit':
        quit()
    else:
        print("Invalid input, try again")
        
