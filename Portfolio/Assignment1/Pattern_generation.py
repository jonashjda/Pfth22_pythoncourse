import time # time is imported to be able to make the sequence generation slower

def patternGenerator(n):
    characters = 0  # Characters is initially set to 0
    characters_increasing = True    # Boolean value of whether or not the sequence is to increase in characters

    for i in range(int(n)):
        """ The program is based on a for-loop in the range of n, which was previously set by the user
        """
        time.sleep(0.05) # Adds a pause at the start of each iteration to make the generation slower

        if characters_increasing == True:   # If-statement that executes if characters_increasing is true
            """For each iteration, 1 is added to 'characters' and '*' are printed based on 'characters'. Once 'characters' reaches 9, 'characters_increasing' is set
            to False to make the pattern go the other way.
            """
            characters = characters + 1
            print('*' * characters)
            if characters == 9:
                characters_increasing = False
        else:   # Else-statement that executes if characters_increasing is False
            """For each iteration, 1 is subtracted from 'characters' and '*' are printed based on 'characters'. Once 'characters' reaches 1, 'characters_increasing' is set
            to True to make the pattern go the other way.
            """
            characters = characters - 1
            print('*' * characters)
            if characters == 1:
                print("*")  # '*' is printed to make the pattern correct, since 'characters' will be set to 2 in the next iteration
                characters_increasing = True

def main():
    num = input("Input the number of lines:")   # Asks for an input of the amount of lines of the sequence to print
    patternGenerator(num)

if __name__ == "__main__":
    main()