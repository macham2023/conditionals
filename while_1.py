i = 0
limit = 1000
students = []
while i < limit:
    
    student = {
        
        "ID" : i + 1,
       "name" : (f"student{i}"), 
        "score" : i + 1
   } 
    students.append(student)
   
    i += 1
print("LIST OF 1000 STUDENTS \n", student)
print(students)
