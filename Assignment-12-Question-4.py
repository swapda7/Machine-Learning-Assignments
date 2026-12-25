#Q4. Write a program which accepts one number and prints that many numbers starting from 1.

def allNums(a):
    ans=list()
    for i in range(1,a+1):
        ans.append(i)
    return ans

def main():
    No=int(input("Enter the Number:"))
    ans=list()

    ans=allNums(No)
    print("List of all numbers:", ans)    

if __name__=="__main__":
    main()