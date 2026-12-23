def Nnum():
     Data = int(input("Enter the element:"))

     Result=0

     for i in range(1,Data+ 1):
      Result = Result + i
      
     return Result

    
def main():

    Ans = Nnum()

    print(Ans)

if __name__=="__main__":
    main()