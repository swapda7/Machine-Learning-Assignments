#Q5

def GradeX(A):
    if(A >= 75):
      return "Distinction"
    elif(A<75 and A>=60):
      return "First Class"
    elif(A<60 and A>=50):        
      return "Second Class"
    elif(A<50):
        return "Fail"

def main():
    No = int(input("Enter Marks: "))

    Ans = GradeX(No)

    print("Grade is :", Ans)

if __name__ == "__main__":
    main()