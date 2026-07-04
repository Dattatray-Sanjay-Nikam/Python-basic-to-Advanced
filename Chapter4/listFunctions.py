marks=[85, 92, 78, 96, 88]
print(len(marks))
print("Maximum marks:" ,max(marks))
print("Minimum marks:" ,min(marks))

#List are mutable.
marks[0]=93
print(marks)
#Slicing in list
print(marks[1:4]) #It will print from index 1 to 3
print(marks[2:]) #It will print from index 2 to end
print(marks[:3]) #It will print from start to index 2

#Function in list
print(sum(marks)) #It will print the sum of all elements in the list
print(marks.sort()) #It will sort the list in ascending order
print(marks)
print(marks.reverse()) #It will reverse the list
print(marks)
print(marks.count(88)) #It will count the number of times 88 is present in the list
print(marks.index(96)) #It will print the index of 96 in the list
print(marks.insert(2,44)) #It will insert 44 at index 2
print(marks)
print(marks.remove(78)) #It will remove 78 from the list
print(marks)
print(marks.pop()) #It will remove the last element from the list
print(marks)
print(marks.pop(1)) #It will remove the element at index 1