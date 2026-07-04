#given is the list of programming languages
#and i have to convert the list into the set and identifies the knwon lagnugaes i knwo

programmingList =["Python","Java","C++","C#","JavaScript","Python","Java"]
print(type(programmingList))

#coverting the list into the set
programmingSet =set(programmingList)
print(type(programmingSet))
print(programmingSet)
print(len(programmingSet)) #this will print the length of the set which is 5 because set will not allow duplicate values