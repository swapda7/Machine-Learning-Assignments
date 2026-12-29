#Q4.

maxNum = lambda a,b :(a<b)

def main():
    No1=int(input("Enter first number:"))
    No2=int(input("Enter second number:"))
    ans=maxNum(a=No1,b=No2)
    if (ans==True):
        print("Minimum number is:", No1)
    else:
        print("Minimum number is:", No2)

if __name__=="__main__":
    main()