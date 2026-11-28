import csv 

file_path = input("Enter the CSV file path: ")

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header)

    for row in reader:
        print(row)