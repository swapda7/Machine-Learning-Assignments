#Write a program which accepts one number and prints cube of that number.

def Cube(a):
    ans=0
    ans=a*a*a
    return ans
    

def main():
    print("Input the no:")
    No1=int(input())

    result=Cube(No1)

    print("Cube of given number is:", result)
    
if __name__=="__main__":
    main()