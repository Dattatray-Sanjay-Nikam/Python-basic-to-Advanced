#Dictinary in python
Student = {
     "name" : "Datta",
    "age" : 25,
    "city" :"Pune",
    "rollNumber": 39,
    "name" : "rushu",
}

print(Student)
print(type(Student))
print(len(Student))
print(Student["name"])
print(Student["name"]) #it will print the latest name  i.e rushi

#update value in the dictionary
Student["age"]=23
print(Student)

#insert new value in the dictionary
Student["nickname"]="Nana"
print(Student)

#removing value from the dictionary
Student.pop("nickname")
print(Student)