fruits = ["apple", "grapes", "banana", "lemon", "orange"]
#get a value
print(fruits[1])
#add value to the list
fruits.append("mangos")
print(fruits)

fruits.remove("grapes")
print(fruits)

fruits.insert(2, "strawberries")
print(fruits)

fruits.pop(2)
print(fruits)
#replace a value
fruits[3] = "blueberries"
print(fruits)