def sequence(count):
    string = "0"
    n1 = 1
    n2 = 0
    for i in range(count-1):
        newnum = n1 + n2
        string += f"0{str(newnum)}"
        n1 = n2
        n2 = newnum
    print(string)

def main():
    sequence(15)

if __name__ == "__main__":
    main()