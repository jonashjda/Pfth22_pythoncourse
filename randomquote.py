import random

quotes = [
        "Do well",
        "Do better",
        "Youre good",
        "Awesome job!"
    ]

def printQuote(num):
    for i in range(num):
        a = random.randint(0, 3)
        print(f"Quote {i+1}:", quotes[a])

def main():
    val = input("How many quotes would you like?")
    if val.isdigit() == False:
        print("Incorrect input")
        main()
    else:
        printQuote(int(val))

if __name__=="__main__":
    main()