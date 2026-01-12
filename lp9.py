'''
Question:
You are developing multiplicationTable.py for a primary school teacher who wants to generate
a multiplication table for numbers up to N. Develop a program that creates an NxN
Multiplication table taking the value N through command line arguments and it should write
multiplication table to the Excel spreadsheet.

'''

'''

#some functions:
{work-book-name}.active - (not a function just a property) to select a workbook and make default worksheet in it active
{work-sheet-name}.title - (not a function just a property) to give name/title of the work sheet in excel workbook
{work-sheet-name}.cell(i,j,v) ; where i:row, j:column, v:value to be filled in that particular cell
{work-book-name}.save({file-name}) - to save your workbook to an excel file.

sys.argv = to capture input from terminal
sys.argv[0] is always the name of the script.
sys.argv[1] is the value of N you provide. 
We wrap the input in int() to ensure the program treats it as a number rather than text.

sys.exit() or sys.exit(0): These indicate a successful termination. 
By default, sys.exit() uses the code 0, which tells the computer, 
"Everything finished exactly as planned, and there were no errors."

sys.exit(1): This indicates an abnormal termination or a "Failure." 
The number 1 (or any non-zero number up to 255) tells the system, "Something went wrong."

sys.argv - essentially returns a list in which you can access element via their indices

if a folder name has spaces use : cd "folder name along with spaces" ; 
this will correctly acces the directory even if there are spaces in folder name

in mac for usage you have to use python3 filename.py N ; you have to use python3 instead of python similiar to pip3 instead of pip;
in mac and linux you have to probably mention version no. of the program too.

to use .font on l69 it needs to know the current cell so assign the current cell to a variable
'''

import sys
import openpyxl 
from openpyxl.styles import Font

#check if user provided the argument or not
if len(sys.argv)<2:
    print('''You must enter argument N for multiplication table of NxN
          User Guide: python YourPythonFileName.py N ''')
    sys.exit(1)

#Reading argument N from cmd line
n=int(sys.argv[1])

#creating workbook and worksheet and making it active
wb=openpyxl.Workbook()
ws=wb.active
ws.title=f"Multiplication table of {n}X{n}"

#to bold the first row:
boldStyle=Font(bold=True)

#Filling Multiplication Table
for i in range (1,n+1):
    for j in range (1,n+1):
        currentCell = ws.cell(i,j,i*j)

        #bold it if its first row:
        if i==1:
            currentCell.font=boldStyle

#saving workbook to excel file
wb.save(f"Multiplication Table of {n}x{n}.xlsx")

print(f"Multiplication table for {n}X{n} created and saved to an excel file successfully.")