student={
    "Name":"Kunal",
    "Roll_No":12,
    "Branch":"CM",
    "Marks":85
}

print("Dictionary :",student)

#Access the Dictionary

print("Student Name :", student["Name"])

print("Student Roll_No :", student["Roll_No"])

#update disctionary

student["Marks"]=100
print("Student Marks :", student["Marks"])

student["Roll_No"]=21
print("Student Roll_No :", student["Roll_No"])

#delete dictionary
del student["Roll_No"]

print(student)

#looping through dictionary
for key,value in student.items():
    print(key,":",value)

#create dictioary from list
key=["Name","Age","City"]
values=["Rahul",20,"Pune"]

new_dict=dict(zip(key,values))
print(new_dict)