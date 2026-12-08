import argparse

parser = argparse.ArgumentParser(
    description="Display network device information"
)

parser.add_argument(
    "hostname",
    help="Hostname of the network device"
)

parser.add_argument(
    "ip_address",
    help="IP address of the network device"
)

parser.add_argument(
    "--device-type",
    default="Router",
    help="Type of network device (default: Router)"
)

parser.add_argument(
    "--timeout",
    type=int,
    choices=range(1, 61),
    metavar="SECONDS",
    default=10,
    help="Connection timeout in seconds (1-60, default: 10)"
)

args = parser.parse_args()

print("\nNETWORK DEVICE INFORMATION")
print("--------------------------")
print("Hostname:", args.hostname)
print("IP address:", args.ip_address)
print("Device type:", args.device_type)
print("Connection timeout:", args.timeout, "seconds")