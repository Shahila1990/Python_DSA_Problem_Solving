n = int(input('Enter Your Input'))

#method 1
for i in range(n):
    for j in range(n-i-1):
        print(" ", end=" ")
    for k in range(2*i+1):
        print("*", end=" ")
    print()

#method 2
for i in range(n):
    row = " "
    for j in range(n-i-1):
        row+="  "
    for k in range(2*i+1):
        row+="* "
    print(row)
