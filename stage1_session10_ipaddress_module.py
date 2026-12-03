import math
import ipaddress


result = math.sqrt(25)
print(result)


answer = math.sqrt(81)
print(answer)

ip = ipaddress.ip_address("192.168.1.1")
print(ip.version)


ip = ipaddress.ip_address("2001:db8::1")
print(ip.version)


#first practical exercise with ipaddress
ip = ipaddress.ip_address("192.168.10.5")
print(ip)
print(ip.version)


#EXERCISE2
network = ipaddress.ip_network("192.168.10.0/24")

print(network)

#checking if an IP address is in the network
ip = ipaddress.ip_address("192.168.10.5")
print(ip in network)



#Checking multiple IP addresses


# Define the network
network = ipaddress.ip_network("192.168.10.0/24")

print("Network:", network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)
print()

# List of device IP addresses
device_ips = [
    "192.168.10.5",
    "192.168.10.20",
    "192.168.11.10",
    "192.168.10.200"
]

# Check each device IP against the network
for address in device_ips:
    ip = ipaddress.ip_address(address)

    print("Device IP:", ip)
    print("Belongs to network:", ip in network)
    print()



