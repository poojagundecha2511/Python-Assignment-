def Area(L,W):
    Result=None
    Result=L*W
    return Result


def main():
    value1=int(input("Enter the length"))
    value2=int(input("Enter the width"))
    Ans=Area(value1,value2)
    print("Area is:",Ans)


if __name__ == "__main__":
    main()