def prime():
     Data = int(input("Enter the element:"))

     result=0
    

     for i in range (1,Data+1):
        if Data%i==0:
               
         result= result+1  #      
               
            
     if result == 2:
         print("It is Prime")    
     else:
         print("Num is not prime")        

def main():

    prime()
    
if __name__ == "__main__":
    main()
