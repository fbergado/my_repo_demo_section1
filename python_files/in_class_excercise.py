#Excercise 1

for i in range (20):
    if i % 3 == 0:
        print (i)

#Excercise 2
'''
Write a while loop that calculates the sum of all even numbers between 1 and 50 (inclusive). Print the
result.
'''
x = 1
sum_even = 0
while x <= 50:
    if x % 2 == 0:
         sum_even += x
    x+=1
print (sum_even)

#Excercise 3

'''
You are given a list of numbers:
numbers = [5, 8, 2, 15, 10, 3, 7]
Use a for loop to print the numbers greater than 5.

'''    
numbers = [5, 8, 2, 15, 10, 3, 7]
for num in numbers:
    if num > 5:
        print (num, end = " ")
print()


def hello_world():
    print("Hello, World!")
hello_world()

def hello(name="John"):
    print("Hello" ,name)
hello ("Flo")
hello()

'''
FUNCTION EXCERCISE:
Write a function called swap that takes a list of elements and swaps the first and last elements. For
example, if the input to the function is [0,3,8,4,5] the swapped list would be [5,3,8,4,0]. You do not need
to return the list. Test the function like this:
'''
#try:
lst=[0,3,8,4,5]
def swap():
    x == lst(0)
    y == lst((len(lst)-1))
    lst(0) == y
    lst(len(lst)-1) == x
    print (lst[i])

#solution

# def swap(lst):
#     tmp = lst[0]
#     lst[0]=lst[len(lst)-1]
#     lst[len(lst)-1] = tmp
#     print (tmp)