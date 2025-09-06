import webbrowser



def main():
    print("Which class?")
    print("1. Training in the workplace")
    print("2. Programming")
    print("3. VTM (Lecture)")
    print("4. VTM (Class)")

    ClassSelector = input()

    if ClassSelector == "1":
        webbrowser.open("https://brightspace.au.dk/d2l/home/69319")
    elif ClassSelector == "2":
        webbrowser.open("https://brightspace.au.dk/d2l/home/68340")
    elif ClassSelector == "3":
        webbrowser.open("https://brightspace.au.dk/d2l/home/69061")
    elif ClassSelector == "4":
        webbrowser.open("https://brightspace.au.dk/d2l/home/69068")
    else:
        print("Invalid input")
        main()

if __name__ == "__main__":
    main()