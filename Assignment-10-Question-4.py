#Q4. Write a program which accepts one number and prints all even numbers till that number.

def even(x):
    ans=list()
    for i in range(1,x+1):
        if(i%2==0):
            ans.append(i)
    return ans


def main():
    result=list()
    No=int(input("Enter the Number:"))
    result=even(No)

    print(result)


if __name__=="__main__":
    main()