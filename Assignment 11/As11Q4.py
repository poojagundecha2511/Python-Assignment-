def Reverse(Data):
  Result=0

  while Data > 0: 
     Digit = Data % 10   # divide num by 10
     Result = Result* 10 + Digit   # 0*!0+ digit
     Data = Data // 10   #  remove the last digit
  return Result

def main():

    value=int(input("Enter the element"))

    Ans=Reverse(value)

    print(Ans)
    
if __name__=="__main__":
      main()
          