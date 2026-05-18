import random
#fruits_vegetables = ["Tomato", "Brinjal", "Mango", "Chilly", "Apple"]
#for vegetable in fruits_vegetables:
#    print(vegetable)
#    print(vegetable + " Snaks")
#print(fruits_vegetables)

#student_score = [90, 95, 100, 85, 75, 52, 65]

#total_exam_score = sum(student_score)

#sum = 5
#for score in student_score:
#    sum += score
#print(sum)   

#max_score = 0
#for score in student_score:
#    if score > max_score:
#        max_score = score
#print(max_score) 

# Range function with for loop

#for number in range(1, 11, 2):
# print(number)

#total = 0
#for number in range(1, 101):
#    total += number
#print(total) 

# Day 5 Project Password Generator

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9']  
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+'] 

print("Welcome to Py Password Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_numbers = int(input(f"How many numbers would like\n"))
nr_symbols = int(input(f"How many symbols would you like\n"))

# Easy level
#password = ""
#for char in range(0, nr_letters):
#    password += random.choice(letters)

#for char in range(0, nr_numbers):
#    password += random.choice(numbers)

#for char in range(0, nr_symbols):
#    password += random.choice(symbols) 

#print(password)    

# Hard Level

password_list = []
for char in range(0, nr_letters):
    password_list.append(random.choice(letters))

for char in range(0, nr_numbers):
    password_list.append(random.choice(numbers))

for char in range(0, nr_symbols):
    password_list.append(random.choice(symbols)) 

print(password_list)  
random.shuffle(password_list) 
print(password_list) 

password = ""
for char in password_list:
    password += char

print(f"Final Password is: {password}")





