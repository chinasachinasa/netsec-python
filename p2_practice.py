
from pathlib import Path
import argparse

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sample_interface_output.txt"


def parse_interface_output(input_file):
    interfaces = []

    with input_file.open("r") as file:
        for line in file:

            if not line.strip():
                continue

            parts = line.split()

            if len(parts) < 6:
                continue

            if parts[0] == "Interface":
                continue

            if parts[0].endswith("#"):
                continue

            interface = parts[0]
            ip_address = parts[1]
            ok = parts[2]
            method = parts[3]
            status = " ".join(parts[4:-1])
            protocol = parts[-1]

            interface_info = {
                "interface": interface,
                "ip_address": ip_address,
                "ok": ok,
                "method": method,
                "status": status,
                "protocol": protocol
            }

            interfaces.append(interface_info)

    return interfaces


def main():
    parser = argparse.ArgumentParser(
        description="Parse Cisco show ip interface brief output"
    )

    parser.add_argument(
        "input_file",
        nargs="?",
        type=Path,
        default=INPUT_FILE,
        help="Path to the interface output text file"
    )

    args = parser.parse_args()

    try:
        result = parse_interface_output(args.input_file)
        print(result)

    except FileNotFoundError:
        print(f"Error: File not found: {args.input_file}")


if __name__ == "__main__":
    main()
