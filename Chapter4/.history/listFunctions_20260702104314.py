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
 