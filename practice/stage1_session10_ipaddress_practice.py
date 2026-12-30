import ipaddress
import argparse


network = ipaddress.ip_network("10.20.30.64/28")

print("\nNetwork:", network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)

device_ips = [
    "10.20.30.65",
    "10.20.30.70",
    "10.20.30.79",
    "10.20.30.80",
    "10.20.30.64",
    "10.20.30.66",
    "10.20.30.78",
    "10.20.30.95"
]

for address in device_ips:
    ip = ipaddress.ip_address(address)
    
    print("Device IP:", ip)

    if ip == network.network_address:
        print("Network address - cannot assign to device")
    elif ip == network.broadcast_address:
        print("Broadcast address - cannot assign to device")
    elif ip in network:
        print("Valid device IP")
    else:
        print("Outside assigned network")
   # print("Belongs to network:", ip in network)
    #print("Is usable host:", ip in network.hosts())
    print()


# List usable host addresses
print("Usable host addresses:")

hosts = list(network.hosts())

for host in hosts:
    print(host)

# Count addresses
print("Total usable hosts:", len(hosts))
print("Total IP addresses:", network.num_addresses)


#EXERCISE 2
