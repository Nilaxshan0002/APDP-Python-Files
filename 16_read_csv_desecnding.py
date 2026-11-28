import csv

file_path = input("Select the CSV file:")

product = []

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        product.append(row)

product.sort(key=lambda x: int(x[0]), reverse=True)

for row in product:
    print(row[0], "\t",row[1], "\t", row[2], "\t", row[3])