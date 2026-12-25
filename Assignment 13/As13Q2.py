def Area(Radius,PI=3.14):
    Result=None
    Result=PI*Radius*Radius
    return Result

def main():
    value1=int(input("Enter the Radius:"))

    Ans=Area(value1)

    print("Area is:",Ans)


if __name__ == "__main__":
    main()