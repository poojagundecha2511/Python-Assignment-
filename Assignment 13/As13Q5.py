def Grade(Marks):

    if Marks >= 90:
        print("Grade A")

    elif Marks >= 75:
        print("Grade B")

    elif Marks >= 60:
        print("Grade C")

    elif Marks >= 35:
        print("Grade D")

    else:
        print("Fail")


def main():

    value = int(input("Enter Your Marks: "))

    Grade(value)


if __name__ == "__main__":
    main()