
import json
from abc import ABC, abstractmethod
from pathlib import Path

database = "school_data.json"
data = {"student":[],"Teacher":[]}

if Path(database).exists():
    with open(database,"r") as f:
        content = f.read()
    if content:
        data = json.loads(content)   

def save():
    with open(database,"w") as f:
        json.dump(data,f,indent=7) 

class person(ABC):

    @abstractmethod
    def register(self):
        pass
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def show_details(self):
        pass 
    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        else :
            return False 
        
    @staticmethod
    def validate_mob(mob):
        if len(mob) == 10  and mob.isdigit():
            return True
        else:
            return False    
class student(person):
    def get_roles(self):
        return "student"
               
    def register(self):
        name = input("Enter your name = ")
        age = int(input("Enter your age = ")) 
        email = input("Enter your email id = ")
        roll_no = int(input("Enter your roll number ="))
        fathers_name = input("Enter your father's name = ")
        mothers_name = input("Enter your mothers name = ")
        Class = int(input("enter your last class = "))


        if not person.validate_email(email):
            print("invalid email ")
            return 
        for i in data['student']:
            if i["roll_no " ] == roll_no:
                print("you are already exist ;")
                return 

        data["student"].append({
            "name": name,
            "age": age,
            "roll no ": roll_no,
            "email ": email,
            "father's name": fathers_name,
            "mother's name ": mothers_name,
            "class " : Class,
            "grades" : {}

        })  
        save()
        print(f"student {name} registered;")    

    def show_details(self):
            roll_no = int(input("enter your roll no ="))
            for s in data["student"]:
                if s["roll no "] == roll_no :
                    grades = s["grades"]
                    print(f"Name = {s["name"]}")
                    print(f"father's name = {s["father's name"]}")
                    print(f"mother's name = {s["mother's name "]}")
                    print(f"class = {s["class "]}")
                    print(f"email = {s["email "]}")
                    print(f"age = {s["age"]}")
                    print(f"Grades = {s["grades"]}")
                    return
    def add_grades(self):
        name = input("enter your name = ")
        roll_no = int(input("enter your roll no = "))
        subject = input("sunject =")
        marks = float(input("enter your marks = "))

        for i in data["student"]:
            if i["roll no "] == roll_no:
                i["grades"][subject] = marks
                save()
                print("your grades added sucessfully;")
                return 
        print("student not found ;")

    
class Teacher(person):
    def get_roles(self):
        return "Teacher"
    
    def register(self):
        name = input("enter your name = ")
        age = int(input("enter yuour age ="))
        salary = int(input("enter your salary = "))
        father_name = input("enter your father's name = ")
        email = input("enter your email = ")
        mob = (input("enter your mobile number = "))
        subject = input("enter your subject name that you teach = ")

        if not person.validate_email(email):
            print("invalid email ")
            return 
        if not person.validate_mob(mob):
            print("invalid mobile number please check it again and try again ;")
            return
        
        for i in data['Teacher']:
            if i["mob  " ] == mob:
                print("you are already exist ;")
                return 
            
        data["Teacher"].append({
            "name" : name, 
            "age" : age,
            "email" : email ,
            "mob": mob,
            "father's name ": father_name,
            "subject" : subject,
            "salary": salary,
        })    

        save()
        print(f"Teacher  {name} registered;")    
    
    def show_details(self):
        email =  input("enter your mail = ")   

        for t in data["Teacher"] :
            if t["email"] == email:
                print(f"name = {t["name"]}")
                print(f"Father's name = {t["father's name "]}")
                print(f"age = {t["age"]}")
                print(f"subject that you teach = {t["subject"]}")
                print(f"salary = {t["salary"]}") 
                print(f"email = {t["email"]}")  
                print(f"mob = {t["mob"]}")   
            return

stud = student()
teach = Teacher() 
print("press 1 for register a Student. ")
print("press 2 for register a Teacher. ")
print("press 5 to show details of the Student. ")
print("press 4 to show the details of Teacher .")
print("press 3 to add the grades of the Student. ")


choice = int(input("enter your choice what you want to perform = "))

if choice == 1:
    stud.register()

elif choice == 2:
    teach.register()

elif choice == 3:
    stud.add_grades()

elif choice == 4:
    teach.show_details() 

elif choice == 5:
    stud.show_details() 



