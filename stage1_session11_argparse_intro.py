import argparse
import ipaddress

import argparse

parser = argparse.ArgumentParser()

parser.add_argument("hostname")

args = parser.parse_args()

print("Device hostname:", args.hostname)