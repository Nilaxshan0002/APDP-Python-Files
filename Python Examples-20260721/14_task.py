import csv

quantity = 0
price = 0

file_path = input("Enter the CSV file path: ")

with open(file_path,"r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print(header,"Total")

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