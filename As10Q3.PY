def Nnum():
     Data = int(input("Enter the element:"))

     Result= 1     # 1 is given because 1*1 will give 1

     for i in range(1,Data+ 1):   # we had add 1 because the given data will start from 0  so + 1 will add the extra num to it 
      Result = Result * i
      
     return Result

def main():

    Ans = Nnum()

    print(Ans)

if __name__=="__main__":
    main()