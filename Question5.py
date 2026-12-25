#Write a program which accepts one number and checks whether it is divisible by 3 and 5.

def Check(a):
    
    if((a%3 and a%5)==0):
        return True
    else:
        return False

def main():
    print("Enter anycd number:")
    No1=int(input())

    ans=Check(No1)

    print(ans)

if __name__=="__main__":
    main()