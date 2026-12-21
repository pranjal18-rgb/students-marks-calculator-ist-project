#students marks calculator
name=input("enter your name")

M1=float(input("enter marks for Chemistry"))
M2=float(input("enter marks for Maths"))
M3=float(input("enter marks for Physics"))
M4=float(input("enter marks for Biology"))
M5=float(input("enter marks for English"))
M6=float(input("enter marks for History"))
Total=M1+M2+M3+M4+M5+M6
Percentage=Total/6
print("--------RESULT OF STUDENT---------")
print("student name",name)
print("Total",Total)
print("percentage",Percentage)
if Percentage >= 90:
    print("Grade: A")
elif Percentage >= 80:
    print("Grade: B")
elif Percentage >= 60:
    print("Grade: C")
else:
    print("fail")
