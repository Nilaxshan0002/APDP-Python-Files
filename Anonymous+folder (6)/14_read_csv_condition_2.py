import csv

with open("Product.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)

    print("PID\tProduct Name\tQuantity\tPrice\tTotal\tDiscount %")

    for row in reader:
        pid = row[0]
        p_name = row[1]
        p_quantity = int(row[2])
        p_price = int(row[3])

        p_total = p_quantity * p_price

        if p_total > 10000:
            discount_rate = 25
        elif p_total > 5000:
            discount_rate = 15
        elif p_total > 2000:
            discount_rate = 10
        else:
            discount_rate = 0

        print(pid, "\t", p_name, "\t", p_quantity, "\t", p_price, "\t", p_total, "\t", str(discount_rate) + "%")