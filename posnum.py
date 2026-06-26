n = int(input("Enter the number of elements: "))

lst = []

for i in range(n):
    lst.append(int(input()))

print("Positive numbers are:")

for num in lst:
    if num > 0:
        print(num, end=" ")