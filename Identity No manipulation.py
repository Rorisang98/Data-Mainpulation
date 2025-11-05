import datetime
My_name = input("Enter Your Name:")
My_surname = input("Enter Your Surname: ")
ID_No = (input("Enter ID_No: "))
Gender = int(ID_No[6:10])

year_of_birth = '19'+ ID_No[0:2]
Age = 2023 - int(year_of_birth)

My_citizenship = int(ID_No[-3]) 

if My_citizenship == 0:
    citizenship_status = "citizen"
elif My_citizenship == 1:
    citizenship_status = "permanent resident"
else:
    pass

if Gender >= 0000 and Gender <= 4999:
    Gender = "Female"
    Title = "she"
elif Gender >= 5000 and Gender <= 9999:
    Gender = "Male"
    Title = "he"
else:
    Gender = "invalid"



if Gender != "invalid":
    print(f"{My_name} {My_surname} a {citizenship_status} of south africa is a {Gender} and {Title} will be  {Age}  years old in 2023")

