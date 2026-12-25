def palindrome(Data):
  original=Data
  Result=0

  while Data > 0: 
     Digit = Data % 10   # divide num by 10
     Result = Result *10+ Digit 
     Data = Data // 10   #  remove the last digit

  if original== Result:
      print("Palindrome")
  else:
      print("Not Palindrome")

  return Result

def main():

    value=int(input("Enter the element"))

    Ans=palindrome(value)

    print(Ans)
    
if __name__=="__main__":
      main()
          