
# Opening a network inventory file

inventory_file = open("network_inventory1.txt", "r")

# Reading the file contents
content = inventory_file.read()

# Displaying the contents
print(content)

# Closing the file
inventory_file.close()


#Your practical exercise 1

inventory_file=open("network_inventory1.txt","r")
device_data=inventory_file.read()
print(device_data)
inventory_file.close()

#using with statement to open a file
with open("network_inventory1.txt", "r") as inventory_file:
    device_data = inventory_file.read()
    print(device_data)
    