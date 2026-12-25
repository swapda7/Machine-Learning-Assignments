#Q2. Write a program which accepts one number and prints its factors.

def facts(x):
    ans=list()
    for i in range(1,x+1):
        if(x%i==0):
            ans.append(i)
    return ans

def main():
    No=int(input("Enter any Number:"))
    ans=list()

    ans=facts(No)
    print("Factor of given number is:", ans)    

if __name__=="__main__":
    main()