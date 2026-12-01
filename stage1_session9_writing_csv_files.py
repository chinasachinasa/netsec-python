import csv

with open("network_device_report.csv", "w", newline="") as csv_file:
    csv_writer = csv.writer(csv_file)

    csv_writer.writerow(["hostname","ip_address","device_type","status"])
    csv_writer.writerows([
        ["R1", "192.168.1.1", "Router", "Online"],
        ["R2", "192.168.1.2", "Router", "Offline"],
        ["SW1", "192.168.1.3", "Switch", "Online"],
    ])


import csv

with open("network_device_report.csv", "a", newline="") as csv_file:
    csv_writer = csv.writer(csv_file)

    csv_writer.writerow(["R3", "192.168.1.5", "Router", "Online"])