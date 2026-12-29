#Q2.
cubeNum = lambda a: a*a*a

def main():
    no=0
    no=int(input("Enter the Number:"))
    ans=cubeNum(no)
    print("Square of given number is:", ans)

    
if __name__=="__main__":
    main()