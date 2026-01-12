'''
Develop Student Grade Tracker: Accept multiple students names and marks. Store them in a
list of tuples or dictionaries. Display summary reports (average, topper, etc.).

'''

n=int(input("Enter the no. of students : "))

students=[]

for i in range (n):
    name=input(f"Enter the name of student {i+1} : ")
    marks=float(input(f"Enter the marks for student {i+1} : ")) #keep appending multiple dictionaries in a list; each dictionary has 2 key,value pair one of name and other of marks
    students.append({"Name":name,"Marks":marks})

#print(students)

totalMarks=sum(i["Marks"] for i in students)
avgMarks=totalMarks/len(students)

topper=max(students, key=lambda i:i["Marks"]) #this will return a dictionary element

#Display summary report:
print(f'''

--Student Report---
Number of students : {len(students)}
Average Marks : {avgMarks:.2f}
Topper : {topper["Name"]} with marks {topper["Marks"]}

      ''')

print("All the students List")
for i in students:
    print(f"{i["Name"]} : {i["Marks"]}")
