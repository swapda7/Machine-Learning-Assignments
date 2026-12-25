def Square(a):
    ans=0
    ans=a*a
    return ans
    

def main():
    print("Input the number:")
    No=int(input())

    result=Square(No)

    print("Square of:", result)
    
if __name__=="__main__":
    main()