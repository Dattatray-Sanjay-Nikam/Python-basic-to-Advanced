food =input("Enter your favourite food:")
print(food[0:4])

# print  the middle three characters of the strig
mid_index = len(food)//2
output = food[mid_index-1:mid_index+2]
print("Middle three characters of your favourite food is:", output)

#print the last three characters of the string
print("Last three characters of your favourite food is:", food[-3:])