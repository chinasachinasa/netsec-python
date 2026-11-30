class NetworkDevice:
    def __init__(self,hostname,ip_address):
        self.hostname = hostname
        self.ip_address = ip_address
#creating a method because its is a function defined inside the class.
    def display_info1(self):
        print(self.hostname)
        print(self.ip_address)
#creating an object
switch1 = NetworkDevice("SW1", "192.168.1.2")
switch2 = NetworkDevice("SW2", "192.168.1.3")

#printing objects method 1
print(switch1.hostname)
print(switch1.ip_address)

#printing an object method 2 by calling the method
switch2.display_info1()


#EXERCISE 1

class NetworkDevice1:
    def __init__(self,hostname,ip_address):
        self.hostname = hostname
        self.ip_address = ip_address
#display_info() is a method because it is a function defined inside the class.
    def display_info(self):
        print(self.hostname)
        print(self.ip_address)
    
#creating objects
router1 = NetworkDevice1("r1", "192.168.1.1")

router2 = NetworkDevice1("r2", "192.168.1.2")
print(router1.hostname)
print(router2.ip_address)

router2.display_info()




#EXERCISE 3

class NetworkDevice2:
    def __init__(self, hostname, ip_address):
        self.hostname = hostname
        self.ip_address = ip_address

    def display_info2(self):
        print(f"Hostname: {self.hostname}")
        print(f"IP Address: {self.ip_address}")


router4 = NetworkDevice2("R1", "192.168.1.4")
router4.display_info2()