def multiplication(A,b):
    Result=0
    Result=A*b
    return Result

def main():
    A=int(input("enter the first num:"))
    B=int(input("enter the second num:"))
    Ans=multiplication(A,B)
    print("Multiplication of num:",Ans)
if __name__ == "__main__":
    main()