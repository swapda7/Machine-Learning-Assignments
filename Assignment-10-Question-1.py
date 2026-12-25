#Q1. Write a program which accepts one number and prints multiplication table of that number.

def Multiplication(a):
    ans=list()
    for i in range(1,11):
        ans.append(a*i)
        
    return ans

def main():

    ans=list()
    No=int(input("Enter number:"))
    ans=Multiplication(No)

    print("Table of", No ,"is :",ans)

if __name__=="__main__":
    main()