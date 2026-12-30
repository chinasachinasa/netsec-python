#using with statement to open a file
with open("network_inventory1.txt", "r") as inventory_file:
    device_data = inventory_file.read()
    print(device_data)


#using with statement to open a file for writing
with open("network_report.txt", "w") as report_file:
    report_file.write("Network Monitoring report.\n")
    report_file.write("R1 - 192.168.1.1 - Online.\n")
    report_file.write("R2 - 192.168.1.2 - Online.\n")
    report_file.write("R3 - 192.168.1.3 - Offline.\n")


#using "a" mode to append to a file(adding to existing file)

with open("network_report.txt", "a") as report_file:
    report_file.write("Network Device Status Report.\n")
    report_file.write("=" * 32 + "\n")
    
    report_file.write("R1 - Online.\n")
    report_file.write("R2 - Offline.\n")
    report_file.write("SW1 - Online.\n")


#Reading a file line by line

with open("network_report.txt", "r") as report_file:
    for line in report_file:
        print(line.strip())