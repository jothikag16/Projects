#Student grade calculator project

print("Student Grade Calculator")


#Ask for student name and number of subjects
name=input("Enter your Name:")
sub=int(input("Enter Number of Subjects:"))

#ask for max. marks per subject
max_marks=float(input("Enter Maximum marks:"))

#total marks
Total=sub*max_marks
obt=0
#get marks for each subject
for i in range(sub):
    marks=float(input(f" Enter marks of Subject{i+1}:"))
    obt=obt+marks
print(f"marks:{obt}/{Total}")

#calculate percentage
percentage=(obt*100)/Total

#dertermine grade
if(percentage>=80):
    grade="A+"
elif(percentage>=70):
    grade="A"
elif(percentage>=55):
    grade="B"
elif(percentage>=40):
    grade="C"
else:
    grade="fail"

#display result
print(" ")
print("------Result------")
print(" ")
print(f"student name: {name}")
print(f"Total marks: {Total}")
print(f"obtained marks: {obt}")
print(f"Percentage: {percentage}")
print(f"Grade: {grade}")
