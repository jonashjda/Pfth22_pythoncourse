"""_summary_
"""

# A dictionary storing the correct user-information
userInfo = {
    'Jonas': '12345678', 
    'notJonas': 'not12345678'
    }
amountOfTries = 3 # The amount of attempts that the user will have

def usernameAuthorization():
    """
    This function handles authorization of the username by using if-elif-else-statements to check whether the username exists
    in the dictionary containing user-information. The user also has the option to enter 'quit' to quit the process.
    """
    username = input("Please type your username ('quit' to exit): ") # The user is asked to input their username
    if username in userInfo: # If the username exists in 'userInfo', the passwordAuthorization-function is called with the username passed to it
        print(f"Welcome, {username}, nice to see you")
        passwordAuthorization(username)
    elif username == 'quit': # If the user types 'quit' the script is ended
        quit()
    else: # If the username does not exist in 'userInfo', the function is called again to restart the process
        print("Incorrect username, please try again!")
        usernameAuthorization()

def passwordAuthorization(usern):
    """
    Handles authorization of the password corresponding to the username passed to this function. The user also has the option
    to go back or quitting. The user has 3 attempts.
    Input: str: username
    """
    password= input(f"Please type your password ({amountOfTries} attempts) (or type 'back' to go back or 'quit' to exit): ")
    if password == userInfo[usern]: # If the password matches the username in 'userInfo', the process is succesfull
        print("Password correct, access granted!")
    elif password == 'back': # If the user types 'back', usernameAuthorization() is called
        usernameAuthorization()
    elif password == 'quit': # If the user types 'quit', the script is ended
        quit()
    else: # If the password typed is incorrect, the user gets 2 more tries for a total of 3
        for i in range(amountOfTries - 1): # This for-loop handles the amount of attempts and works in the same way as the function itself
            password = input(f"Incorrect password, please try again ({amountOfTries - 1 - i} attempt(s) remaining) (or type 'back' to go back or 'quit' to exit): ")
            if password == userInfo[usern]:
                print("Password correct, access granted!")
                break
            elif password == 'back':
                usernameAuthorization()
            elif password == 'quit':
                quit()
        else: # Once the for-loop is iterated through, if the password was not typed correctly, the restartAuthorization() method is called
            print("Access denied!")
            restartAuthentication()

def restartAuthentication():
    """
    This asks the user whether or not they want to try again by retarting the entire process.
    """
    restartInput = input("Do you want to restart authorization process? (type 'yes' or 'no'): ")
    if restartInput == "yes": # If the user types 'yes', usernameAuthorization() is called in order to restart the process
        usernameAuthorization()
    elif restartInput == "no": # If the user types 'no', the functions ends
        print("Authorization will not restart")
    else: # If the user types anything other than 'yes' or 'no' the function restarts
        print("Invalid input, please try again")
        restartAuthentication()

def main(): # The main function of the script, calls usernameAuthorization()
    usernameAuthorization()

if __name__ == "__main__":
    main()