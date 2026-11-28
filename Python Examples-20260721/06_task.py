#task 01
print("----Input----")
student_name = input("Enter Student Name:")
batch_number=int(input("Enter Batch No.:"))
programming_marks= int(input("Enter Programming Marks:"))
networking_marks= int(input("Enter Networking Marks:"))
pp_marks= int(input("Enter PP Marks:"))
ddd_marks= int(input("Enter DDD Marks:"))
total_marks = programming_marks+networking_marks+pp_marks+ddd_marks
average_marks = float(total_marks / 4)

grade = "Fail"
if average_marks > 79:
    grade = "D"
elif average_marks > 59:
    grade = "M"
elif average_marks > 39:
    grade = "P"
else:
    grade = "Fail"

print()
print("----Output----")
print("Student Name:",student_name)
print("Batch No.:",batch_number)
print("Programming Marks:",programming_marks)
print("Networking Marks:",networking_marks)
print("PP Marks:",pp_marks)
print("DDD Marks:",pp_marks)
print("Total Marks:",total_marks)
print("Average Marks:",average_marks)
print("Final Grade:",grade)