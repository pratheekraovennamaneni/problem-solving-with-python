# right angled triangle
print("============right angled triangle==================") 
rows = 5

for i in range(1, rows + 1):
    print("* " * i)
    
#inverted triangle
print("====================inverted triangle=====================") 
rows = 5

for i in range(rows, 0, -1):
    print("* " * i) 

# numbered triangle
print("============numbered triangle==================")
rows = 5

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# floyds triangle
print("=========================floyds triangle========================") 
rows = 5
num = 1

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
    print()