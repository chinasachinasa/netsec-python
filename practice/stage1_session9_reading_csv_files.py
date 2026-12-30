import csv

with open("network_devices.csv", "r") as csv_file:
    csv_reader = csv.reader(csv_file)

    next(csv_reader)

    for row in csv_reader:
        if row:
            print(row[0], "-", row[1], "-", row[3])