userInfo = {
    'Jonas': '12345678', 
    'notJonas': 'not12345678'
    }

def usernameAuthorization():
    username = input("Please type your username ('quit' to exit): ")
    if username in userInfo:
        print(f"Welcome, {username}, nice to see you")
        passwordAuthorization(username)
    elif username == 'quit':
        quit()
    else:
        print("Incorrect username, please try again!")
        usernameAuthorization()

def passwordAuthorization(usern):
    password= input("Please type your password (or type 'back' to go back or 'quit' to exit): ")
    if password == userInfo[usern]:
        print("Password correct, access granted!")
    elif password == 'back':
        usernameAuthorization()
    elif password == 'quit':
        quit()
    else:
        print("Incorrect password, please try again!")
        passwordAuthorization(usern)

usernameAuthorization()
while True:
    userCommand = input("Now that you're in, type 'quit' to exit: ")
    if userCommand == 'quit':
        quit()
    else:
        print("Invalid input, try again")
        
