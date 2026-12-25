#Q5. 

def allNums(a):
    ans=list()
    for i in range(a,0,-1):
        ans.append(i)
    return ans

def main():
    No=int(input("Enter Number:"))
    ans=list()

    ans=allNums(No)
    print("Reverse is:", ans)

if __name__=="__main__":
    main()