n = 5
# method 1
for i in range(n):
    for j in range(i,n):
        print(" " , end=" ")
    for j in range(i+1):
        print("*", end=" ")
    print()



# method 2
for i in range(n):
    row = ""
    for j in range(i,n):
        row+= "  "
    for k in range(i+1):
        row+= "* "
    print(row)