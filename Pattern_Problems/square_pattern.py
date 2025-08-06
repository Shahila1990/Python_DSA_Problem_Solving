#method 1
for i in range(5):
    for j in range(5):
        print("*", end="  ")
    print()

# method 2
for i in range(5):
    row = ''
    for j in range(5):
        row += '*  '
    print(row)
