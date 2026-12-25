#Q4

def Bin(a):

    ans=list()
    rem=0
    while(a!=0):
        rem=a%2
        a=a//2
        ans.append(rem)
    ans.reverse()
    return ans        

def main():
    No=int(input("Enter Number:"))

    ans=Bin(No)
    print(ans)

if __name__=="__main__":
    main()