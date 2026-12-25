#Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(x,y):
    
    if x>y:
        return x
    else:
        return y

def main():
    print("Input first number:")
    No1=int(input())

    print("Input second number:")
    No2=int(input())

    ans=ChkGreater(No1,No2)

    print("Greater number is:", ans)

    
if __name__=="__main__":
    main()