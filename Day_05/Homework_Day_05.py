'''
#1. create a student dictionary to store a student's details:
		#Name: Rahul
		#Age: 20
		#Branch: Computer Engineering
		
	#i) Display the complete dictionary.
	#ii) Write a program to display the student's age using the key Age.
student = {
    "Name" : "Rahul",
    "Age" : 20,
    "Branch" : "Computer Engineering"
}
print(f"Student details {student}")

def age(name,student):
    age = student.get("Age")
    print(age)
age("Rahul",student)
'''

'''
#2. Create a dictionary named products with the following data:
		#'Laptop': 50000,
		#'Mouse': 500,
		#'Keyboard': 1000
		#i) display the price of Mouse.
		#ii) update price of keyboard to 1200
products = {
    "Laptop" : 50000,
    'Mouse': 500,
    'Keyboard': 1000
}
def GetPrice(mouse,products):
    price = products.get("Mouse")
    print(price)
GetPrice("Mouse",products)

def UpdatePrice():
    products["Keyboard"] = 1200
    print(products)
UpdatePrice()
'''

'''
#Write a function calculate_grade() that accepts marks and returns:

	#A for marks >= 90
	#B for marks >= 75
	#C for marks >= 50
	#F for marks < 50

def calculate_grade():
    try:
        marks = float(input("Enter the obtained marks"))
        if(marks<0):
            print("Invalid Marks")
        elif(marks>= 90):
            print("Grade = A")
        elif(marks>= 75):
                print("Grade = B")
        elif(marks>= 50):
                print("Grade = C")
        elif(marks< 50):
                print("Grade = F")
        else:
            print("Invalid Marks")
    except(ValueError):
          print("Enter numeric value only")
calculate_grade()
'''    

'''
#Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number():
      num = int(input("Enter any number with more than 2 digits"))
      rev_num = 0
      while (num > 0):
            digit = num % 10
            rev_num = rev_num * 10 + digit
            num = num // 10
      print(rev_num)
reverse_number()
'''