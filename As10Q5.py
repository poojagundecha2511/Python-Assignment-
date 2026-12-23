def oddnum():
     Data = int(input("Enter the element:"))

     for i in range (1,Data+1):
         if i%2!=0:
             print(i)


def main():

    oddnum()
    
if __name__ == "__main__":
    main()
print("This Are Odd Num")    