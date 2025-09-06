def sequence(count):
    """
    Input: int: count (the amount of numbers to be printed)
    Output: The sequence
    """
    string = "0"    # Starts of with a string just containing "0"
    n1 = 1  # The first number
    n2 = 0  # The second number
    for i in range(count-1): 
        newnum = n1 + n2    # A new number is defined by adding n1 and n2
        string += f"0{str(newnum)}" # "0" and the new number is added to the string by using string concatenation
        n1 = n2 # n1 is set to what n2 was previously
        n2 = newnum # n2 is set to the new number previously defined
    print(string) # Lastly, the entire string is printed

def main():
    sequence(16) # The function is called with a number passed to it

if __name__ == "__main__":
    main()