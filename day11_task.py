"""Coding exercises:-
Write a Python function square_all(numbers) that takes a list of numbers as
input and returns a new list containing the square of each number in the
input list. Use the map() function with a lambda function to implement this."""

# list_1=input("enter the number separed by comma to create new list:")
# new_list=[int(i) for i in list_1.split(",")]
# print(new_list)
# square_all=map(lambda i:i**2,new_list)
# print(list(square_all))

"""Write a Python function filter_positive(numbers) that takes a list of numbers
as input and returns a new list containing only the positive numbers from
the input list. Use the filter() function with a lambda function to implement
this.
# """
# list_1=input("enter the numbers separeted by comma:")
# new_list=[int (i)  for i in list_1.split(",")]
# print(new_list)
# reslut=filter(lambda i: i>0 ,new_list)
# print(list(reslut))

"""Write a Python function calculate_factorial(n) that calculates the factorial of
a given number n . Use the reduce() function with an appropriate lambda
function to implement this.
"""
# reslut=0
# n=int(input ("enter the number:" ))
# from functools import reduce
# new_list=[i for i in range(1,n+1)]
# reslut=reduce(lambda a,b:a*b,new_list)
# print(f"factorial of given list is {new_list}and is {reslut}")

"""Write a Python function count_vowels(string) that takes a string as input and
returns the count of vowels (a, e, i, o, u) in the input string. Use the reduce()
function with an appropriate lambda function to implement this."""

my_string=input("enter thr string to count vowel")
name=[i for i in my_string]
print(name) 

def vowel():
    print(name.count['a'])
    print(name.count['e'])
    print(name.count['i'])
    print(name.count['u'])
vowel()    

from functools import reduce
reslut=reduce(vowel,name)
print(reslut)