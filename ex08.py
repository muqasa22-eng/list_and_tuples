student=("BSIT-12", "sara",88)
# Unpack the tuple
roll_no, name, marks = student
print(f"Roll No:{roll_no}")
print(f"Name:{name}")
print(f"marks:{marks}")
student_list=list(student)
student_list[2]= 95
student = tuple(student_list)
print("Updated Student record:" + str(student))




 
       
 


