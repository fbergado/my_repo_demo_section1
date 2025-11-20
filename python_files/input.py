name=input("enter your name")
print("Hello,",name)


# num = int (input("Enter a number"))
# print(num)
# num = num * 2
# print (num)


# try catch statement

try:
    num = int (input("Enter a number"))
    print(num)
    num = num * 2
    print (num)
except:
    print("invalid- not a number")


with open("movies.txt") as file:
    for line in file:
        print (line.strip()) #doesnt print on new line

with open("heights.txt") as file:
    for line in file:
        print(line.strip())
        info = line.strip().split()
        print(info)
        print(f"{info[0]} {info[1]} is {int(info[2])} inches tall")


