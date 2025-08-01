for i in range(5):
    for j in range(i+1):
        print('*' , end=" ")
    print()



for i in range(5):
    row = ""
    for j in range(i+1):
        row += "* "
    print(row)