import csv

total = 0
with open("record.csv","r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header)

    for row in reader:
        print(row)
        total = total + int(row[2])

    print("Total is ", total)
        