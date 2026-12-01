# what is array?
# => An Array in Python is a collection of multiple values stored in a single variable.

#Example

fruits="apple"
fruits="banana"
fruits="mango"

#now using list

fruits=["apple","banana","mango"]

#list can be mixed data types

values=[1,"abc",True]
print("values",values)

#you can access list values using index position 

#index always start from zero in forword direction.

#in revers we can access element -1 backword direction

#i want to access mango hero?

print(fruits[2])

#accessing using reverse

print(fruits[-1])

#update

print("before",fruits[1])

fruits[1]="water melon"

print("after",fruits[1])

#remove

fruits.remove(fruits[1])
print(fruits)

#add

fruits.append("pine apple")
print(fruits)

#insert
fruits.insert(2,"kiwi")
print(fruits)

#search
print("search",fruits.index("kiwi"))

#pop

fruits.pop(2)
print(fruits)

#length
print(len(fruits))

#concatenating

vegetables=["pototo","tomato"]
result =vegetables+fruits
print("result",result)

#sort

#Ascending

numbers=[10,30,5,100,9,8,1,2,200]
numbers.sort()
print("sort",numbers)


#reverse(descending order)

numbers.sort(reverse=True)
print("descending sort",numbers)

#sorted will create new array

numbers=[10,38,45,67,22,33]
sortedArray=sorted(numbers)
print("sorted array",sortedArray)

#as it
print("sorted array",numbers)

#sorted reverse

sortedReverse = sorted(numbers,reverse=True)