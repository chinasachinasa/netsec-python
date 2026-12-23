
import csv
import argparse
from pathlib import Path


# Locate the folder containing this Python script
project_folder = Path(__file__).resolve().parent


# FUNCTION 1: Count failed login attempts
def count_failed_logins(log_file):
    failed_counts = {}

    with open(log_file, "r") as file:
        for line in file:
            log_entry = line.strip()

            if not log_entry:
                continue

            parts = log_entry.split()

            if len(parts) < 2:
                continue

            if parts[0] == "FAILED":
                ip_address = parts[1]

                if ip_address in failed_counts:
                    failed_counts[ip_address] += 1
                else:
                    failed_counts[ip_address] = 1

    return failed_counts


# FUNCTION 2: Sort and select the top IP addresses
def get_top_failed_ips(failed_counts, top_n):
    sorted_counts = sorted(
        failed_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    top_results = sorted_counts[:top_n]

    return top_results


# FUNCTION 3: Write results into a CSV file
def write_report_csv(top_results, output_file):
    with open(output_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["IP Address", "Failed Attempts"])

        for entry in top_results:
            writer.writerow(entry)


# FUNCTION 4: Coordinate the entire program
def main():

    parser = argparse.ArgumentParser(
        description="Count failed login attempts by IP address"
    )

    parser.add_argument(
        "--top",
        type=int,
        default=5,
        help="Number of top IP addresses to display"
    )

    args = parser.parse_args()

    if args.top < 1:
        parser.error("--top must be at least 1")

    # Build the input file path
    log_file = project_folder / "sample_auth.txt"

    # Count failed login attempts
    failed_counts = count_failed_logins(log_file)

    # Get the requested number of top IP addresses
    top_results = get_top_failed_ips(failed_counts, args.top)

    # Build the output CSV path
    output_file = project_folder / "failed_login_report.csv"

    # Write results to CSV
    write_report_csv(top_results, output_file)

    # Display results
    print("\nTOP FAILED LOGIN IP ADDRESSES")
    print("=" * 35)

    for ip_address, count in top_results:
        print(f"IP Address: {ip_address} | Failed Attempts: {count}")

    print(f"\nCSV report saved to: {output_file}")


# Run main() only when this file is executed directly
if __name__ == "__main__":
    main()
