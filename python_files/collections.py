cart = ["apples", "bananas", "cherries"]
cart.append("donuts")
cart.append("milk")
cart.append("eggs")
print(cart)

#remove items
cart.remove("bananas")
print(cart)
cart.pop(2)
print(cart)

#removes the last element (like a stack)
# cart.pop(cart)

cart.append("bananas")
cart.append("bananas")
print(cart)
cart.sort()
print(cart)

#slicing 
fruit_basket=cart[2:4]
print(fruit_basket)
count_bananas=cart.count("bananas")
print(count_bananas)


squares = []

for i in range (1,5):
    squares.append(i*i)
print(squares)

#list comprehension

#str.startswith("b")
b_cart = [item for item in cart if item.startswith("b")]
print(b_cart)

inventory = [0] * 10
inventory[4]=100
print (inventory)


# empty_list=[]
# empty_list[4]=100
#cant happen


#sets
#cant be altered/ cant be duplicates
book_genres = {"mystery", "science fiction", "fantasy"} 
book_genres.add("romance")
print(book_genres)

nums = [1,1,2,2,3,3,4,4,5,5]
unique=set(nums)
print(unique)

#Dictionary
fav_snacks={"Flo": "granola bar", "steve":  "ice cream", "patrick":"nutella"}
f_snacks=fav_snacks["Flo"]
print(k_snacks)
fav_snacks["Flo"] = "chips"

for key in fav_snacks:
    print(key, fav_snacks[key])

for person, snack in fav_snacks.items():
    print (person, snack)

if "Jack" in fav_snacks:
    print(fav_snacks["Jack"])
else:
    fav_snacks["Jack"] = "pop corners"