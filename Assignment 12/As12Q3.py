import module as m

def main():

    Value1=int(input("Enter the first value"))
    Value2=int(input("Enter the second value"))

    Ans=m.Addition(Value1,Value2)
    print("Addition is",Ans)

    Ans=m.Substraction(Value1,Value2) 
    print("Substraction is",Ans)

    Ans=m.Multiplication(Value1,Value2) 
    print("Multipicationis",Ans)

    Ans=m.Division(Value1,Value2) 
    print("Divisionis",Ans)

if __name__ == "__main__":
    main()