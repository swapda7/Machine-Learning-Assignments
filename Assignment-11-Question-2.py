#Q2. Write a program which accepts one number and prints count of digits in that number.

def countDig(a):
    cnt=0

    while(a!=0):
        a=a//10
        cnt=cnt+1

    return cnt

def main():

    No=int(input("Enter Number:"))

    ans=countDig(No)
    print("Count of digits of given number:", ans)

if __name__=="__main__":
    main()