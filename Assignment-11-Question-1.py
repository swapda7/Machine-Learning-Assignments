#Q1. Write a program which accepts one number and checks whether it is prime or not.

def chkPrime(x,y):
    for i in range(len(y)):
        if(a%b[i]==0):
            return False
        return True

def getNums(x):
    ans=list()
    for i in range(2,x):
        ans.append(i)
    return ans     

def main():

    No=int(input("Enter Number:"))

    listNum=getNums(No)
    print("All the numbers till the given value:",listNum)

    ans=chkPrime(a=No , b=listNum)
    if(ans==True):
        print("Prime Number")
    else:
        print("Not Prime")


if __name__=="__main__":
    main()