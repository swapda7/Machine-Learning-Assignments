#Q7.
div = lambda a : (a%5==0)     

def main():
    No=int(input("Enter the number:"))
    ans=div(No)
    print("Divided by 5:", ans)

if __name__=="__main__":
    main()