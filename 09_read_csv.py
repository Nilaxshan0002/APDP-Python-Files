import csv

with open("record.csv","r") as file:
    reader = csv.reader(file)

    for row in reader: 
        print(row)
        