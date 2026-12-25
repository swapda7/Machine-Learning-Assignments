#Q3. Write a program which accepts one number and prints sum of digits.

def Sum(a):
    rem=0
    sum=0

    while(a!=0):
        rem=a%10
        a=a//10
        sum=sum+rem

    return sum

def main():

    No=int(input("Enter Number:"))

    ans=Sum(No)
    print("Sum of the digits:", ans)

if __name__=="__main__":
    main()