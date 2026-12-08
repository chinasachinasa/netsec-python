import argparse

parser = argparse.ArgumentParser(
    description="Check network device connection settings"
)

parser.add_argument(
    "hostname",
    help="Hostname of the network device"
)

parser.add_argument(
    "--timeout",
    type=int,
    default=10,
    help="Connection timeout in seconds (default: 10)"
)

args = parser.parse_args()

print("Device hostname:", args.hostname)
print("Connection timeout:", args.timeout)
print("Timeout data type:", type(args.timeout))