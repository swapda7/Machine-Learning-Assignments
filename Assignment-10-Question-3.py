#Q3.
def factMult(a):
    ans=1
    for i in range(1,len(a)+1):
        ans=ans*i

    return ans




def fact(a):
    ans=list()
    for i in range(1,a+1):
        ans.append(i)
    return ans


def main():
    result=list()
    No=int(input("Enter the Number:"))
    result=fact(No)

    print(result)
    result=factMult(result)

    print(result)



if __name__=="__main__":
    main()