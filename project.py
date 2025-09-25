print("As half prymiad '*'s ")
n = int(input("Enter the number of rows: ")) 
reverse = 0
for i in range(n):
    for j in range(reverse,n): 
        print("*", end="")
    reverse+=1
    print()