import argparse

parser = argparse.ArgumentParser()

parser.add_argument("hostname")
parser.add_argument("--ip", default="Not provided") #USING A DEFAULT VALUE FOR OPTIONAL ARGUMENTS
#parser.add_argument("--ip") -- This is an optional argument, but it does not have a default value. If the user does not provide a value for this argument, it will be set to None.

args = parser.parse_args()

print("Device hostname:", args.hostname)
print("Device IP address:", args.ip)