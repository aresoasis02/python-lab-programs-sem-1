'''

Consider a studData.xlsx file. The file has the USN, Name and CGPA of the students in the
class. Develop a program to find the first topper of the class.


openpyxl.load_workbook()
ws.openpyxl.iter_rows() - to iterate through each row one by one

values_only=True ; bcz each cell returns other properties too like font,size, and other properties in which we only want its value
min_row=n; to start from a particular row since first one is usually header we start with 2
name,usn,cgpa = row ; for row in ws.iter_rows() , this multiple assignment we assign different elements of a tuple to different variables.
max_row ; if you only want to read first ten rows you can use this
by default max_row is upto which data is available.

since terminal is open in developer direcotry in python terminal in vs code it won't be able to find that file so either give its
location wrt to the location where terminal is opened or open the terminal in current working directory

use (.) to represent current directory 
use (..) to represent parent direcotry; you can use it multiple times.
'''

import openpyxl

#Loading Excel File
wb=openpyxl.load_workbook("./Python/lab program sem 1/studData.xlsx")
ws=wb.active

#initialising variables to store topper details
topperName=""
topperUSN=""
topperCGPA=-1 #starting v.low so to compare from each value


#iterating through each row starting from 2nd to the end, to find max cgpa
for i in ws.iter_rows(min_row=2, values_only=True):
    name,usn,cgpa=i

    if type(cgpa)==float and cgpa>topperCGPA:
        topperName=name
        topperUSN=usn
        topperCGPA=cgpa


#Displaying Topper
print(f'''
---First Topper of the Class---
Topper's Name : {topperName}
Topper's USN  : {topperUSN}
Topper's CGPA : {topperCGPA}
      
 ''')







