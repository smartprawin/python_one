# print("praveen")
import sys

print("Python is working on:", sys.version)

#features:

#1) English- 40% of python. :very easy to learn.
#2) interpreted language: translate or execute line by line.
#3) dynamically typed: python does not require declaration of variable.
#4) Large community: support to fix bugs or build libraries
#5) cross platform: platform independent. run on multiple applications such as windows, mac, linux
#6) object oriented programme (OOPS): class : blueprint.

#variables:

#1) global variable: variable which is defined outside the function.
#2) local variable: variable which is defined inside the function.

#types of variables:

#1) mutable: can be changed
#2) immutable: cannot be changed

#1) string: immutable
#2) list: mutable
#3) tuple: immutable
#4) dictionary: mutable
#5) set: mutable

#variables:
#it cannot start with a number
#it can only have  a-zA-Z0-9_
#it is case sensitive
#we cannot use keywords as variable name

v="praveen"
x=1
y='a'
z=True
print(type(v))
print(type(x))
print(type(y))
print(type(z))

print((v))
print((x))
print((y))
print((z))

# myvar:good
# myvar2 : good
# my_var : good
# MYVAR: good
# 123myvar: bad
# %myvar : bad
# abc_myvar : good
# myvar1_MYVAR: good

#Docstring:
#1) single line docstring
#2) multiline docstring 
'''
1) single line docstring
2) multiline docstring
'''

#good practice : always use small case and seperate the variable with underscore if there are 2 numbers.
#first_name = 'krish'
#middle_name = 'james'
last_name = 'bhargav'
age = 16
x= 10
first_name = 'krish'

#pep8: python enhancement proposal, code style guide,  
#1) use 4 spaces for indentation
#2) use lowercase for variable name,
#3) use camelcase for class name

#pep8 standards: style guide
#1) limit all line to 79 characters
#2) use lowercase for function name and variable name
#3) python is indenented lanuage so use indentation
#4) use docstring and # to explain the function and module or leave comments
#5) how to do what to do and when to do


#Data Structures:
#1) list : ordered, allow duplicates, mutable(changeable)(Good Girl friend)
#2) tuple : ordered, allow duplicates, immutable(Adamant Girl friend)
#3) dictionary : ordred, no duplicates, mutable (Possessive Girl Friend)
#4) set : unordered, no duplicates, Slightly mutable (Bad girl friend)

x=1
x='praveen'
x=True
x=1.1

print("value of x is : ",x)

x=20
print("Execution started")
if x==0:
    print("x is zero")
else:
    if x%2==0:
        print("x is even")
    else:
        print("x is odd")

    



#Decorators: Add addtional features but not changing the structure of the face
#1) @property : converts a method into a property, property is read only, cannot be changed, cannot be deleted, cannot be called, cannot be overridden
#2) @classmethod : converts a method into a class method
#3) @staticmethod

#Data types:
#Integer(Whole number) | Float(Decimal number) | String ('String', '123', "praveen") | Boolean(True/False) 
#1) String
#2) Integer
#3) Float
#4) Boolean
#5) List
#6) Tuple
#7) Dictionary
#8) Set

#operators:
#1) arithmatic operator
#2) assignment operator
#3) comparison operator
#4) logical operator
#5) identity operator
#6) membership operator

#arithmatic operator:
#1) + addition
#2) - subtraction
#3) * multiplication
#4) / division
#5) % modulus
#6) // floor division
#7) ** exponent

x = 'malayalam'
y = 'bangalore'
i=len(x)
j=len(y)
# print(x," is equal to lenth of ",i)

if x == x[::-1]:
    print(x," is palindrome")
else:
    print(x," is not palindrome")   

print(True+True) #Answer is 2
print(True+False) #Answer is 1

#string functions:
#1) capitalize
#2) upper
#3) lower
#4) title
#5) swapcase
#6) replace
#7) split
#8) join    
#9) strip   
#10) lstrip 
#11) rstrip             

x='praveen'
print(x.capitalize())
print(x.upper())
print(x.lower())
print(x.title())
print(x.swapcase())
print(x.replace('e','E'))
print(x.split('e'))
print(x.join('e'))
print(x.strip('p'))
print(x.lstrip('p'))
print(x.rstrip('e'))

len(x)
print(x)
a='1'

print(x+a)

#slicing:
#1) start:end:step
#2) start:end
#3) start:step
#4) :end:step
#5) :end 
#6) :step

x='praveen'
print("Slicing starts here")
#str[start index:end index:step]
#sytax for slicing is [start:end:step]
print(x[1:4:1])
print(x[0:4])
print(x[1::1])
print(x[:4:1])
print(x[:4])
print(x[::1]) 
print(x[::-1]) 

#End of video 5
#Start of video 6



