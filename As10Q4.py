def evennum():
     Data = int(input("Enter the element:"))

     for i in range (1,Data+1):
         if i%2==0:
             print(i)


def main():

    evennum()
    
if __name__ == "__main__":
    main()