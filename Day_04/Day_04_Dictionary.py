'''student_dict = {
    "roll_no" : 12,
    "name" : "ram",
    "std" : 9,
    "marks" : 90
    }
print(student_dict)
roll = student_dict["roll_no"]
print(f"Roll no = {roll}")

roll_get = student_dict.get("roll_no")
print(f"By using get funtion, Roll no = {roll_get}")

student_dict["school"] = "Sraswati"
print(student_dict)

allkeys = student_dict.keys()
print(allkeys)

allvalues = student_dict.values()
print(allvalues)

for student_key in student_dict.keys():
    print(student_key)

for student_values in student_dict.values():
    print(student_values)

student_dict["marks"] = 100
print(student_dict)
'''

employee = {
    "emp_id" : 101,
    "emp_name" : "mrunal",
    "emp_dept" : "IT",
    "emp_salary" : 3
}

print(employee)
print("--------------------------------------------------------")

#add new key value par emp_joindt
employee["emp_joindt"] = 2025
print(employee)

#Print employee dept name
print("--- Department ---")
empdept = employee["emp_dept"]
print(empdept)

#print all keys one by one
print("--- Keys ---")
for keys in employee.keys():
    print(keys)

#print all values one by one
print("--- Values ---")
for values in employee.values():
    print(values)

