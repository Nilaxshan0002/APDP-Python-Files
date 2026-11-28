import csv

quantity = 0
price = 0

file_path = input("Enter the CSV file path: ")

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header)

    for row in reader:
        print(row)
        pid = row[0]
        p_name = row[1]
        p_quantity = int(row[2])
        p_price = int(row[3])
        p_total = p_quantity * p_price
        print("PID: ",pid)
        print("Product Name: ",p_name)
        print("Product Quantity: ",p_quantity)
        print("Product Price: ", p_price)
        print("Product Total: ",p_total)
        print("----------------")