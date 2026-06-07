#write a function to check whether the number is positive or negative
def demo():
    a=int(input("enter value of a"))
    if a>0:
        print("no is positive")
    else:
        print("no is negative")
demo()

#check number is even or odd
def even_odd():
 no=int(input("enter number"))
 if no%2==0:
       print("number is even")
 else:
    print("number is odd")
even_odd() 

#write a function that accepts two numbers and return greater number
def greater_number(a,b):
   if a>b:
      return a
   else:
      return b
greater_number(10,20)

#whether the person is eligible to vote (age>18)
def eligible_to_vote(age ):
   if age>18:
      print("eligible to vote:",age)
   else:
      print("not eligible to vote:",age)
eligible_to_vote(20)

#check whether a number is divisible by 5
def number(no):
   if no%5==0:
      print("no is divisible by 5")
   else:
      print("no is not divisible by 5")
a=int(input("enter number"))
number(a)

#write a function to check whether the given number is a leap year or not
def leap_year(year):
   if year%400==0:
      print("it is leap year")
   else:
      print("it is leap year")
leap_year(2000)

#check whether a character is vowel or consonant
def vowel_consonant(ch):
   if ch=='A'or ch=='E' or ch=='I' or ch=='O' or ch=='U':
      print("it is vowel")
   else:
      print("it is consonant")
c=input("enter character")
vowel_consonant(c)

#find largest among three
def largest_number(a,b,c):
   if a>b and a>c:
      print("a is greater")
   elif b>a and b>c:
      print("b is greater")
   else:
      print("c is greater")
    
#calculate the sum of numbers from 1 to 100
def sum():
   s=0
   for i in range(1,101):
    s=s+i
   print("sum of numbers=",s)  
sum()   

#multiplication of given number
def multiplication(no):
   for i in range(1,11):
      print(no*i)
multiplication(5)

#calculate and return the square of number
def Square(num):
   res=num*num
   print(res)
Square(2)

#calculate factorial of given number

def factorial():
   fact=1
   i=1
   for i in range(1,11):
    fact=fact*i
    print("factorial number:",fact)
factorial()

#check whether given number is prime or not
def prime(no):
   if no>1:
      for i in range(2,no):
         if no%1==0:
            print("it is not prime number")
            break;
         else:
           print("it is prime number",no)
   else:
      print("it is not prime number",no)
a=int(input("enter no"))
prime(a)

#calculate sum of digit of a number
def sum_of_digit(no):
   sum=0
while no>0:
      digit=no%10
      sum=sum+digit
      no=no//10
      print("sum of digit=",sum)
sum_of_digit(456)

#return sum of all numbers from 1 to n 
def sum_of_all_number(n):
   sum=0
   for i in range(1,n):
      while n>0:
        d=n%10
        sum=sum+d
        n=n//10
        return sum
sum_of_all_number(10)

#List programs

#create a list of 10 numbers and print it
List=[10,20,30,40,50,60,70,80,90,100]
print("the numbers present in the list are:",List)

#find largest elememt in the list
List1=[10,20,30,40]
largest=List1[0]
for i in List1:
 if i>largest:
    largest=i
print("the largest number is:",largest)

#find smallest element in the list
List1=[10,20,30,40]
smallest=List1[0]
for i in List1:
 if i<smallest:
   smallest=i
print("the smallest number is:",smallest)

#calculate sum of all elements
sum=0
List1=[10,20,30,40]
for i in List1:
   sum=sum+i
print("sum of all elemnts:",sum)

#calculate the average of all elements present in the list
List1=[10,20,30,40]
avg=0
sum=0
for i in List1:
   sum=sum+i
   avg=sum/len(List1)
print("avg of all elements present in the list is:",avg)
   
#6.Write a program to count how many even numbers are present in a list. 
list2=[2,3,4,5,6,7,8,9]
count=0
for i in list2:
   if i%2==0:
      count=count+1
print("the even numbers are present ",count)
   
#7.Write a program to create a new list containing only the odd numbers from an existing list
numbers = [12, 5, 8, 19, 24, 7, 10]
odd_numbers = []

for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)

print("Odd numbers:", odd_numbers)

#8.Write a program to find whether a given element exists in a list. 
numbers=[10,20,30,40]
element=int(input("enter number:"))
if element in numbers:
   print("elememnt exists in the list")
else:
   print("element doesnot exists in the list")

#Program to reverse a list without using built-in reverse functions.
no = [10, 20, 30, 40, 50]
reversed_list = []

for i in range(len(no) - 1, -1, -1):
    reversed_list.append(no[i])

print("Original list:", no)
print("Reversed list:", reversed_list)
   
#find the second largest element in the list
List=[10,20,30,40,50,60,70,80,90,100]
largest = numbers[0]
second_largest = numbers[0]
for i in List:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i
print("Second largest element:", second_largest)
   
#dict program

#1.Create a dictionary to store a student's name, age, and city, and print the dictionary
student={"name":"sonia","age":18,"city":"pune"}
print(student)

#2.Write a program to print all the keys of a dictionary. 
dict={"name":"sonia","age":18,"city":"pune"}
for i in dict:
 print(i)

#4.Write a program to add a new key-value pair to an existing dictionary
dict={"name":"sonia","age":18,"city":"pune"}
dict["designation"]="HR"
print(dict)

#5.Write a program to update the value of an existing key in a dictionary. 
dict={"name":"sonia","age":18,"city":"pune"}
dict["designation"]="manager"
print(dict)

#6.Write a program to check whether a given key exists in a dictionary. 
dict={"name":"sonia","age":18,"city":"pune"}
i=input("enter key")
for i in dict:
   print(i)

#7.Write a program to remove a key-value pair from a dictionary
dict={"name":"sonia","age":18,"city":"pune"}
dict.pop("name")
print(dict)

#8.count the total number of key pair values
dict={"name":"sonia","age":18,"city":"pune"}
print(len(dict))

#9. print all keys and their corresponding values
dict={"name":"sonia","age":18,"city":"pune"}
for i in dict:
   print("key value:",i)
   print(dict[i])

#10. find the student with highest marks
marks = {"Rahul": 85, "Priya": 92, "Amit": 78}
highest_student = ""
highest_marks = 0
for student in marks:
    if marks[student] > highest_marks:
        highest_marks = marks[student]
        highest_student = student
print(highest_student)
print(highest_marks)




