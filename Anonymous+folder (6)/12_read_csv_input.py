import csv

total_quantity = 0
total_price = 0

with open("Product.csv", "r") as file:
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
        print("Product Name: ", p_name)
        print("Product Quantity: ", p_quantity)
        print("Product Price: ", p_price)
        print("Product Total: ", p_total)
        print("------------------")

        quantity = int(row[2])
        price = int(row[3])

        total_quantity += quantity
        total_price += price

print("Total Quantity =", total_quantity)
print("Total Price Value =", total_price)