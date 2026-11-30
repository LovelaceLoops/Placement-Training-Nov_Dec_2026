'''
#Multiplication Table
num = int(input("Enter a number"))
print(f"Multiplication Table of {num}")
for i in range (1,11):
    print(f"{num * i}")
'''

'''
#Swapping of two numbers
a = 10
b = 20
a,b = b,a
print(f" a = {a}")
print(f" b = {b}")
'''

'''
#Finding greatest between three numbers
a = int(input("Enter first number"))
b = int(input("Enter second number"))
c = int(input("Enter third number"))

if (a>b and a>c):
    print("a is greatest")
elif (b>c and b>a):
    print("b is greatest")
else:
    print("c is greatest")
'''

'''
#Farenheit to Celsius conversion
frah =float(input("Enter the temperature in Farenheit"))
print(f"Temperature in Celsius = {(5/9)*(frah-32)}")
'''

'''
#Check the number of vowels from text
text = "Hello World"
vowel = "aeiou"
count = 0
list = []
for char in text:
    if char in vowel and char not in list:
        list.append(char)
        count += 1

print(f"Number of vowels = {count}")
print(f"Vowels = {list}")
'''

'''
#Divisiblity test for 5
num_list = [34,45,90,55,80,55,12]
list_5 = []
for num in num_list:
    div = num % 5
    if div == 0 or div == 5:
        list_5.append(num)
print(list_5)
#Print unique elements from the list using set
unique = list(set(list_5))
print(unique)
'''

'''
#Check for Leap Year
year = int(input("Enter the year"))
if year % 4 == 0 or year % 400 == 0 and year % 100 != 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
'''

'''
#print
#0
#0 1
#0 1 2 
#0 1 2 3 
#0 1 2 3 4
for i in range(1,6):
    for j in range (i):
        print(j,end=" ")
    print("\n")
'''

'''
#Reverse the digits of the number
num = int(input("Enter any number with more then 2 digits:-"))
rev_num = 0
while num > 0:
    digit = num% 10
    rev_num = rev_num*10 + digit
    num = num//10
print(rev_num)
'''

'''
#Palindrome number
num = int(input("Enter any number with more then 2 digits:-"))
temp = num
print(f"given number is {num}")
rev_num = 0
while num > 0:
    digit = num% 10
    rev_num = rev_num*10 + digit
    num = num//10
print(f"reversed number is {rev_num}")
if temp == rev_num:
    print(f"{temp} is a palindrome")
'''

'''
#Addition of n numbers
num =int(input("Enter the number"))
count = num
sum = 0
while count > 0:
    sum += count
    count -= 1
print(sum)
'''

'''
#Find the largest from the list
list = [10,20,30]
print(list)
largest = 0
for num in list:
    if num > largest:
        largest = num
print(f"largest number is {largest}")
'''

'''
#Find the smallest number from the list 
list = [10,20,5]
print(list)
smallest = list[0]
for num in list:
    if num < smallest:
        smallest = num
print(f"smallest number is {smallest}")
'''

'''
#Print the count of odd and even numbers in a list
list = [1,2,3,4,5,6,7,8,9]
even = 0
odd = 0
for num in list:
    if num%2 == 0:
        even+=1
    else:
        odd+=1
print(f"Total even numbers are {even}")
print(f"Total odd numbers are {odd}")
'''

'''
#Simple function add subtraction multiplication division
num1 = int(input("Enter first number"))
num2 = int(input("Enter second number"))
def add(num1,num2):
    print(num1+num2)
def sub(num1,num2):
    print(num1-num2)
def mul(num1,num2):
    print(num1*num2)
def div(num1,num2):
    print(num1/num2)

add(num1,num2)
sub(num1,num2)
mul(num1,num2)
div(num1,num2)
'''

'''
#temperature conversion using function
frah = float(input("Enter temperature in farenheit"))
def convert(frah):
    print(f"Temperature in Celsius = {(5/9)*(frah-32)}")

convert(frah)
'''

'''
#Area of circle using function
radius = int(input("Enter the radius of the circle"))
def area(radius,pi = 3.14): #pi is default parameter
    A = pi*radius*radius
    print(f"Area of the circle with radius {radius} is {A}")
area(radius)
'''

'''
#Calculate simple interest
principle = int(input("Enter the principle amount"))
time = float(input("Enter time in years"))
def interest(principle,time,rate=0.7):
    print(f"Simple interest on amount {principle} is {(principle*time*rate)/100}")
interest(principle,time)
'''

'''
#Create dictionary of countries and captails and print
world = {
    "India" : "Delhi",
    "Japan" : "Tokyo",
    "France" : "Paris",
    "Australia" : "Cambara",
    "Nepal" : "Katmandu"
    }
print(world)

print("--- Countries ---")
for keys in world.keys():
    print(keys)

print("--- Capitals ---")
for values in world.values():
    print(values)

def GetCapital(world,Country):
    capital = world.get(Country)
    print(capital)
GetCapital(world,"India")
'''

'''
#Create a student dictionary and print marks of the student from dictionary
student = {
    "name" : "Mrunal",
    "marks" : 100
}
def mark(student,name):
    mark = student.get("marks")
    print(mark)
mark(student,"Mrunal")
'''


