import csv

file_path = input("Select the CSV file:")

product = []

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        product.append(row)

while True:
    print("---Menu---")
    print("1. Asecending Order")
    print("2. Desecending Order")
    print("3. Total")
    print("4. Discount Rate")
    print("5. Exit")

    choice = input("Select the number:")

    print()
    if choice == "1":
        product.sort(key=lambda x: int(x[3]))

        for row in product:
            print(row[0], "\t",row[1], "\t", row[2], "\t", row[3])
        
        print()
    elif choice == "2":
        product.sort(key=lambda x: int(x[3]), reverse=True)

        for row in product:
            print(row[0], "\t",row[1], "\t", row[2], "\t", row[3])
        
        print()
    elif choice == "3":
        for row in reader:
            pid = row[0]
            p_name = row[1]
            p_quantity = int(row[2])
            p_price = int(row[3])
            p_total = p_quantity * p_price
            print(pid,"\t",p_name,"\t",p_quantity,"\t",p_price,"\t",p_total)
        print()
    elif choice == "4":
        for row in reader:
            pid = row[0]
            p_name = row[1]
            p_quantity = int(row[2])
            p_price = int(row[3])
            p_total = p_quantity * p_price
            dicount_rate = "";
            if p_total > 10000:
                dicount_rate = "25%"
            elif p_total > 5000:
                dicount_rate = "15%"
            elif p_total > 2000:
                dicount_rate = "10%"
            else:
                dicount_rate = "0"
            print(pid,"\t",p_name,"\t",p_quantity,"\t",p_price,"\t",p_total,"\t",dicount_rate)
        print()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid selection")

