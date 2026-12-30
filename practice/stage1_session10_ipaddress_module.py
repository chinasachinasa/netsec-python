
import math
import ipaddress


# ==========================================
# EXERCISE 1: Using the math module
# ==========================================

result = math.sqrt(25)
print("Square root of 25:", result)

answer = math.sqrt(81)
print("Square root of 81:", answer)


# ==========================================
# EXERCISE 2: Checking IPv4 and IPv6 versions
# ==========================================

ip = ipaddress.ip_address("192.168.1.1")
print("IPv4 address:", ip)
print("IP version:", ip.version)

ip = ipaddress.ip_address("2001:db8::1")
print("IPv6 address:", ip)
print("IP version:", ip.version)


# ==========================================
# EXERCISE 3: Creating an IPv4 address object
# ==========================================

ip = ipaddress.ip_address("192.168.10.5")

print("IP address:", ip)
print("IP version:", ip.version)


# ==========================================
# EXERCISE 4: Creating a network object
# ==========================================

network = ipaddress.ip_network("192.168.10.0/24")

print("Network:", network)

ip = ipaddress.ip_address("192.168.10.5")

print("Does IP belong to network:", ip in network)


# ==========================================
# EXERCISE 5: Checking multiple device IPs
# Network: 192.168.10.0/24
# ==========================================

network = ipaddress.ip_network("192.168.10.0/24")

print("\nNetwork:", network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)

device_ips = [
    "192.168.10.5",
    "192.168.10.20",
    "192.168.11.10",
    "192.168.10.200"
]

for address in device_ips:
    ip = ipaddress.ip_address(address)

    print("Device IP:", ip)
    print("Belongs to network:", ip in network)
    print()


# ==========================================
# EXERCISE 6: Counting usable host addresses
# Network: 192.168.20.0/26
# ==========================================

network = ipaddress.ip_network("192.168.20.0/26")

print("\nNetwork:", network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)

device_ips = [
    "192.168.20.5",
    "192.168.20.20",
    "192.168.20.10",
    "192.168.20.200"
]

for address in device_ips:
    ip = ipaddress.ip_address(address)

    print("Device IP:", ip)
    print("Belongs to network:", ip in network)
    print()

# List usable host addresses
print("Usable host addresses:")

hosts = list(network.hosts())

for host in hosts:
    print(host)

# Count addresses
print("Total usable hosts:", len(hosts))
print("Total IP addresses:", network.num_addresses)


# ==========================================
# EXERCISE 7: Checking network membership
# Network: 192.168.20.0/27
# ==========================================

network = ipaddress.ip_network("192.168.20.0/27")

device_ips = [
    "192.168.20.25",
    "192.168.20.40",
    "192.168.20.1",
    "192.168.20.30",
    "192.168.20.31",
    "192.168.20.32"
]

for address in device_ips:
    ip = ipaddress.ip_address(address)

    print("Device IP:", ip)
    print("Belongs to network:", ip in network)
    print()


# ==========================================
# EXERCISE 8: Checking usable host addresses
# ==========================================

network = ipaddress.ip_network("192.168.20.0/27")

device_ips = [
    "192.168.20.25",
    "192.168.20.40",
    "192.168.20.1",
    "192.168.20.30",
    "192.168.20.31",
    "192.168.20.32"
]

for address in device_ips:
    ip = ipaddress.ip_address(address)

    belongs_to_network = ip in network
    is_usable_host = ip in network.hosts()

    print("Device IP:", ip)
    print("Belongs to network:", belongs_to_network)
    print("Is a usable host:", is_usable_host)
    print()
