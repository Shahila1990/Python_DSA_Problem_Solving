n = int(input("Enter the number of rows?"))

# methode 1
for i in range(n):
    for j in range(i+1):
        print(" ", end = " ")
    for k in range(i,n):
        print("*", end = " ")
    print()


# methode 2
for i in range(n):
    row =""
    for j in range(i+1):
        row+= "  "
    for k in range(i,n):
        row+= "* "
    print(row)