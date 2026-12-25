def vowelcount(Data):
    if Data in "aeiou":
        print("vowel")
    else:
        print("consonant")    

def main():

    value=input("Enter the Value:")
    vowelcount(value)


if __name__ == "__main__":

    main()