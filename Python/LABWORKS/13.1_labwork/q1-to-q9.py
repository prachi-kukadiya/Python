# question 1:
array=[1, 2, 3, 4, 5]

for i in array:
    print(i)


# question 2:
array=[1, 2, 3, 4, 5]

total = 0

for i in array:
    total = total + i

print("Sum of all elements:", total)

# question 3:
array=[1, 2, 3, 4, 5]

maximum=max(array)
minimum=min(array)

print("Maximum value:", maximum)
print("Minimum value:", minimum)

# question 4:
array=[1, 2, 3, 4, 5]

array.insert(2,7)
print("Updated array:", array)

# question 5:
array=[1, 2, 3, 4, 5]

array.remove(3)
print("Updated array:", array)

# question 6:
array=[1, 2, 3, 4, 5]
array[2]=30

print("Updated array:", array)

# question 7:
array=[1, 2, 3, 4, 5]

search=int(input("Enter element to search :"))

if search in array:
    print("Element found :",array.index(search))
else:
    print("Element not found.")


# question 8:

array1=[10,20,30,40,50]
array2=[60,70,80,90,100]

array3= array1 + array2

print("Combined array:", array3)

# question 9:
array=[1, 2, 3, 4, 5]

array.sort()
print("Sorted list:",array)