#creating a file:
file=open('student.txt','w')
#writing data to the file:
file.write("hi friends!")
file=open('student.txt','r')
data=file.read()
print(data)
#again we are writing the data which means,previous data will be override/erase and new data will be occur
file=open('student.txt','w')
file_data="hello students how are you!"
file.write(file_data)
file=open('student.txt','r')
data=file.read()
print(data)
#append mode:
#to prevent data loss, we need to open the file in append mode-"a"
file=open('student.txt','a')
new_data="welcome to python programming"
file.write(new_data)
file=open('student.txt','r')
data=file.read()
print(data)
file.close()
#
file=open("student.txt",'a')
new_data1='''\nI can do
I will definitely achieve this
I am the best'''
file.write(new_data1)
file=open('student.txt','r')
data=file.read(10)#passing the number to read mode,which means the number of character will be present
print(data)
file.close()

file=open('student.txt','r')
#readline()will read each and every line one by one
#print(file.readline())
#print(file.readline())
for line in file:
    print(line)

#file open with  "with open"
with open('student.txt','r') as file:
    for line in file:
        print(line)
#CSV FILE:

import csv
with open('TeastingFile2.csv', 'w') as f:
    data=[['name', 'age'], ['ravi', 20], ['raju', 30]]
    writer = csv.writer(f)
    writer.writerows(data)
    
import csv
with open('test1.csv', 'r') as f:
    data=csv.reader(f)
    print(data)
    print(list(data))

# Prime Numbers

file = open("prime.txt", "w")

for num in range(2, 1001):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        file.write(f"{str(num)}'\n'")
file.close()
print("Prime numbers saved successfully")

#SHOPPING BILLING:
product = input("Enter product name: ")

quantity = int(input("Enter quantity: "))

price = float(input("Enter price: "))
individual_cost = quantity * price

print("Individual Cost:", individual_cost)
total= individual_cost

print("Total Bill:", total)
file= open("shopping_bill.txt", "w")

file.write("SHOPPING BILL\n")
file.write("Product: " + product + "\n")
file.write("Quantity: " + str(quantity) + "\n")
file.write("Price: " + str(price) + "\n")
file.write("Individual Cost: " + str(individual_cost) + "\n")
file.write("Total Bill: " + str(total) + "\n")

file.close()