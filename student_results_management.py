students = []
def add_student():
    n = int(input("How many students?: "))
    for i in range(n):
        student_name = input("Enter your name: ")
        student_age = int(input("Enter your age: "))
        print(f"====Enter all subject marks====")
        subject_1 = int(input("Social: "))
        subject_2 = int(input("Science: "))
        subject_3 = int(input("English: "))
        subject_4 = int(input("Maths: "))
        subject_5 = int(input("Hindi: "))
        student = {
            "name" : student_name,
            "age" : student_age,
            "marks" : [subject_1, subject_2, subject_3, subject_4, subject_5] 
        }  
        students.append(student)
    highest = 0
    top_student =""    
    for student in students:
        marks = student["marks"] 
        total = sum(marks)
        average = sum(marks)/len(marks)
        print("student name: ", student["name"])
        print("total marks are: ", total)
        print("average marks are: ", average)
        if all(mark >= 35 for mark in marks):
            print("you are pass!, Congratulations ")
        else:
            print("you are fail!, try next time ") 
       
        if(average > highest):
            highest = average 
            top_student = student["name"]  
    print(f"highest scoring stutent in class is: " , highest, top_student)      

          
add_student() 

        
