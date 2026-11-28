name = input("Student Name:")
batch_number = int(input("Enter Batch Number:"))
programming_marks = int(input("Enter Programming Marks:"))
networking_marks = int(input("Enter Networking Marks:"))
pp_marks = int(input("Enter PP Marks:"))
ddd_marks = int(input("Enter DDD Marks:"))

total_marks = programming_marks + networking_marks + pp_marks + ddd_marks
average_marks = total_marks / 4
 
print("Student Name:",name)
print("Enter Batch Number:",batch_number)
print("Enter Programming Marks:",programming_marks)
print("Enter Networking Marks:",networking_marks)
print("Enter PP Marks:",pp_marks)
print("Enter DDD Marks:",ddd_marks)
print("Enter Total Marks:",total_marks)
print("Enter Average Marks:",average_marks)

if total_marks>79:
    print("D")
elif total_marks>59:
    print("M")
elif total_marks>39:
    print("P")
else:
    print("Fail")

