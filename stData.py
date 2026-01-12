import openpyxl
import random

# 1. Initialize Workbook
wb = openpyxl.Workbook()
ws = wb.active # No parentheses used here
ws.title = "Class Data"

#ws.append(any data here like in form of a list) ; it will add that as row each element as different element in a row

# 2. Add Headers 
ws.append([ "Name","USN", "CGPA"])

# 3. Generate 50 Students
for i in range(1, 101):
    # Creating USN in format 25ug1bycsXXXX
    # :04d ensures the number is 4 digits (e.g., 0001, 0002)
    usn = f"25ug1bycs{i:04d}"
    
    # Generic name for testing
    name = f"Student_{i}"
    
    # Generate a random CGPA between 7.00 and 10.00
    # round(..., 2) keeps it to two decimal places
    cgpa = round(random.uniform(6.0, 10.0), 2)
    
    # Add the row to the sheet
    ws.append([name, usn, cgpa])

# 4. Save the file
wb.save("studData.xlsx")
print("Successfully created studData.xlsx with 50 student records.")