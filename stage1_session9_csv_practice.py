import csv
with open("network_devices.csv", "r") as csv_file:
    with open("online_network_devices.csv", "w", newline="") as output_file:
        csv_reader = csv.reader(csv_file)
        csv_writer = csv.writer(output_file)

        next(csv_reader)
        csv_writer.writerow(["hostname", "ip_address","device_type", "status"])
        for row in csv_reader:
            if row and row[3] == "Online":
                csv_writer.writerow(row)
    