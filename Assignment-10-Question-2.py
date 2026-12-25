#Q.2#Write a program which accepts one number and prints sum of first N natural numbers.

def Sum(a):
    ans=0
    for i in range(1,a+1):
        ans = (ans+i)
    return ans


def main():
    ans=list()
    No=int(input("Enter the number:"))
    ans=Sum(No)

    print("Sum of first", No ,"Natural number:",ans)


if __name__=="__main__":
    main()