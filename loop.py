#Loop - To repeata set of instructions
x = 0
while(x<=5):
    print(x)
    x=x+1


    #whileloop
    x = 0
    y = 0
    while (x<=10):
        x=x+1
        if x%2 ==0:
            print(x)

            #forloops
            for y in range(0,10):
                print(y)

                days = ("Mon", "Tue", "Wednes", "Thur", "Fri", "Sat", "Sun")
for d in days:
    if d == "Fri":
        print("yayyyyyyyyyyy!!! its friday")
        break
    print(d)

    days = ("Mon", "Tue", "Wednes", "Thur", "Fri", "Sat", "Sun")

for d in days:
    if d == "Tue":
        continue  
    if d == "Fri":
        print("yayyyyyyyyyyy!!! it's friday")
        break
    print(d)
