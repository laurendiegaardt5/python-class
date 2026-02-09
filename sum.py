
count = 0
total = 0
while count <= 20:
    total += count  
    count += 1      

print("The sum of numbers from 0 to 20 is:", total)

for y in range (1,11):
    if y ==5:
        break
    print(y)

    name = input("Enter your name:")
    print(f"Hello, {name}!")
    
    is_logged_in = True