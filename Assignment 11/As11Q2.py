def Digit(Data):
  Result=0

  while Data > 0: 
   
   Data = Data//10

   Result = Result+1

  return Result

def main():

    value=int(input("Enter the element"))

    Ans=Digit(value)

    print(Ans)
    
if __name__=="__main__":
      main()
          