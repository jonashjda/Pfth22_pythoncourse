amountOfTries = 3
userInfo = {
    'Jonas': '12345678', 
    'notJonas': 'not12345678'
    }

def authorization(usern):
    print(f'Welcome {usern}, please type your password:')
    password = input()
    if password == userInfo[usern]:
        print("Welcome")


while True:     
    print('Please type your username:')
    username = input()
    if username == '':
        break
    elif username in userInfo.keys():
        authorization(username)