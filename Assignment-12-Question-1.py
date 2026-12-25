#Q1. Write a program which accepts one character and checks whether it is vowel or consonant.

def chkVol(a):
    if (a=='A' or a=='E' or a=='I' or a=='O' or a=='U'or a=='a' or a=='e' or a=='i' or a=='o' or a=='u'):
        return True
    else:
        return False

def main():
    Char=input("Enter the Character:")
    ans=False

    ans=chkVol(Char)
    if (ans==True):
        print("Its a vowel")
    else:
        print("Its a consonant")

if __name__=="__main__":
    main()