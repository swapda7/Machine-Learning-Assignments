#Q.5
def chkifSame(a,b):
    if(a==b):
        return True
    else:
        return False

def rev(list1):
    i=0
    size=len(list1)
    ans=0

    for i in range(size):
        ans = (ans * 10) +list1[i]  
    return ans    

    """while(size!=0):
        ans=(ans*10)+list1[i]
        i=i+1
        size=size-1
    return ans"""

def Nums(a):
    rem=0
    numlist=list()

    while(a!=0):
        rem=a%10
        a=a//10
        numlist.append(rem)

    return numlist

def main():

    No=int(input("Enter Number:"))

    ans=Nums(No)
    print(ans)

    ans=rev(ans)

    print(ans)

    ans=chkifSame(a=No, b=ans)
    if (ans==True):
        print("palindrome")
    else:
        print("Not palindrome")

if __name__=="__main__":
    main()