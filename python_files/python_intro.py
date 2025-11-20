print("Hello, World!")

# single line comment

'''
MULTI 
LINE
COMMENT !!!!
'''

# x=100
# y=10
# x=10

# highlight + command + / to comment/decomment

x = 100
y = 10.1
x = "Hello"
print(x)

# Math operators 

x = 100
y = 10
z = x / y

print(z) #will print as decimal in default
#Truncate
#option 1 
z = int(z)
print(z)
#option 2
z = x // y
print(z)

#-------------------------------

min_val = min (10,1)
print (min_val)

#powers: i.e 2^4
#option 1
raised = pow (2,4)
print (raised)
#option 2
raised = 2**4
print (raised)

#-------------------------------
#if statements 

#INDENTS under statement
if x < 0:
    print ("negative")
else:
    print("positive")

#and or statments
if x < 0 and y < 0:
    print ("negative")
if x < 0 or y < 0:
    print ("one negative")

#else if statements

if x < 0:
    print ("negative")
elif y < 0:
    print ("negative")
else:
    print ("positive")
    
#-------------------------------
# LOOPS
counter = 0

while counter < 10:
    print(counter)
    counter += 1


a_list = [1,2,3,4,5]

for i in range (5):
    print(i, a_list[i])

for i in range(1,len(a_list)):
    print(i, a_list[i])

for i in range(len(a_list)-1, -1, -1):
    print(i,a_list[i])

for i, val in enumerate (a_list):
    print(i, val)
print()

for value in a_list:
    print(value, end= " ")
print()


#----------------------------- September 2


full_name = "Floresse Bergado"
first = full_name[0]
last = full_name[-1]

#Slicing a String

#str[start.index: end.index]

first_name=full_name[0:8]
#can omit 0 "[:8]" it will assume from the beginning 
print(first_name)

last_name=full_name[9:16]
#can omit last vale "[9:] it will assume until the end"
print(last_name)

#-----------------------------





