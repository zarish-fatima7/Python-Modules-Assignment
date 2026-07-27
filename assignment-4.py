#      python modules assignment


#              part A math module


import math
print(math.sqrt(144))
print(math.pow(7,4))
print(math.pi)
radius=10
print(math.pi*10**2)


 #        part B  random module
import random
dice=("here we print random no:",random.randint(50,100))
print(dice)
otp=('here we generate otp',random.randint(1000,5999))
print(otp)
fruit=["apple","banana","peach","pomegrant","cherry","dates","mangos"]
print(random.choice(fruit))


#          part C date and time 
from datetime import datetime
print(datetime.now())             
from datetime import date
print(date.today())
import time
print("started")
time.sleep(3)
print("finished")

#           part  D   python CSV  
import csv
file=open("python.csv","r")
data=csv.reader(file)
for row in data:
 print(file)

file.close()

#  filter
import csv
file=open("python.csv","r")
data=csv.reader(file)
for row in data:
    file.csv()
    file.close()
    if "C" in row[1] and "Total income" in row[11]:
        print(row)
(())

        # i have done this assignment