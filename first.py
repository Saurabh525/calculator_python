# python program to create a simple calculator

# Function to add two numbers 
 
def add(num1,num2):
     return num1 + num2 

# Function to substract two numbers 
def sub(num1,num2):
     return num1 - num2 

# Function to multiply two numbers 
def multiply(num1,num2):
     return num1 * num2  

# Function to divide two numbers 
def divide(num1,num2):
     return num1 / num2 

# Function to average two numbers 
def avg(num1,num2):
     return (num1 + num2)/2  

#Step-2: user input 
print("Please select a operation:\n " \
      "1. Addition\n" \
      "2. Substraction\n" \
      "3. Multiplication\n" \
      "4. Division\n" \
      "5. Average\n") 

select = int(input("Select a operation from 1,2,3,4,5: ")) 

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

#Step-3: Print the result 

if select == 1:
     result=  add(num1, num2)
     print(num1, "+", num2,  result)
     
elif select == 2:
     print(num1, "-", num2, "= ", \
           sub(num1, num2)) 
     
elif select == 3:
     print(num1, "*", num2, "= ", \
            multiply(num1, num2))
     
elif select == 4:
     print(num1, "/", num2, "= ", \
           divide(num1, num2))

elif select == 5:
     print("(",num1, "+", num2, ")", "/", "2", "= ", \
           avg(num1, num2)) 
    
else:
     print("Invalid selection! please try again!")
     