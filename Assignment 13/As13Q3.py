def perfect(Data):
   
    Result=0
    
    for i in range(1,Data):

        if Data %i==0:
          Result=Result+i

    if Result == Data:
        print("Perfect Number")

    else:
        print("Not Perfect Number")



def main():
    value=int(input("Enter The Value:"))
    perfect(value)
if __name__ =="__main__":
    main()