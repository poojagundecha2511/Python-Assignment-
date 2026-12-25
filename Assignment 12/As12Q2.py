def factor(Data):

    for i in range(1,Data+1):
       if Data % i == 0:
           print(i)

def main():
    value=int(input("Enter The Number"))
    factor(value)
if __name__ == "__main__":
    main()