def Division():
    A= int(input("Enter the number:"))
    if(A%3==0 and A%5==0):
        print("Num is divisble by 3 and 5")
    else:
       print("Num not is divisble by 3 and 5")
    
def main():
    Division()
if __name__ =="__main__":
    main()