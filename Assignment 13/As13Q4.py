def Binary(Data):
    Result = 0
    count = 1

    while Data > 0:
        Digit = Data % 2
        Result = Result + Digit * count
        Data = Data // 2
        count = count * 10

    return Result


def main():
    value = int(input("Enter the number: "))

    Ans = Binary(value)

    print("Binary Equivalent is:", Ans)


if __name__ == "__main__":
    main()