import csv

file_path = input("Enter the CSV file path: ")

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header)

    for row in reader:
        if int(row[2]) > 100:
            print(row[0], row[1],row[2],row[3])