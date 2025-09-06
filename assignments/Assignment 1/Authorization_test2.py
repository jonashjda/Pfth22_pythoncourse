correctUsername = "Jonas"
correctPassword = "12345678"
amountOfTries = 3

def UsernameAuthorization():
    username= input("Please type your username: ")
    if username == correctUsername:
        print(f"Welcome, {username}, nice to see you")
        PasswordAuthorization()
    else:
        print("Incorrect username, please try again!")
        UsernameAuthorization()

def PasswordAuthorization():
    password= input(f"Please type your password ({amountOfTries} attempts): ")
    if password == correctPassword:
        print("Password correct, access granted!")
    else:
        for i in range(amountOfTries - 1):
            password = input(f"Incorrect password, please try again ({amountOfTries - 1 - i} attempt(s) remaining): ")
            if password == correctPassword:
                print("Password correct, access granted!")
            else:
                print("Access denied!")
                RestartAuthentication()

def RestartAuthentication():
    restartInput = input("Do you want to restart authorization process? (type 'yes' or 'no'): ")
    if restartInput == "yes":
        UsernameAuthorization()
    elif restartInput == "no":
        print("Authorization will not restart")
    else:
        print("Invalid input, please try again")
        RestartAuthentication()

def main():
    UsernameAuthorization()

if __name__ == "__main__":
    main()