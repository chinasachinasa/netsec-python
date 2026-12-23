# P1: Failed Login Counter

## Project Overview

A Python network security project that analyses authentication logs, identifies failed login attempts, counts failures by IP address, and generates a CSV report showing the IP addresses with the highest number of failed attempts.

## Features

- Reads authentication log entries from `sample_auth.txt`.
- Identifies failed login attempts.
- Counts failed attempts for each IP address using a Python dictionary.
- Sorts IP addresses by failure count in descending order.
- Displays the top five IP addresses by default.
- Supports custom result limits using the `--top` command-line argument.
- Exports results to `failed_login_report.csv`.
- Includes automated tests using pytest.
- Uses pathlib for reliable project file paths.

## Project Files

| File | Description |
|---|---|
| `p1_practice.py` | Main application |
| `sample_auth.txt` | Sample authentication log |
| `failed_login_report.csv` | Generated CSV report |
| `test_p1_practice.py` | Automated tests |

## Requirements

- Python 3.12 or later
- pytest

No additional third-party packages are required by the application.

## How to Run

Activate the project virtual environment, then run:

```powershell
python p1_practice.py
```

By default, the program displays the five IP addresses with the highest number of failed login attempts.

### Customise the number of results

Display the top three:

```powershell
python p1_practice.py --top 3
```

Display the top two:

```powershell
python p1_practice.py --top 2
```

View available command-line options:

```powershell
python p1_practice.py --help
```

The program rejects values below 1.

## CSV Report

The program generates `failed_login_report.csv` containing:

- IP Address
- Failed Attempts

The report is overwritten each time the application runs.

## Running Tests

Run the automated tests with:

```powershell
python -m pytest -v test_p1_practice.py
```

The tests verify:

1. Failed login counting.
2. Sorting and selecting the top IP addresses.
3. CSV report generation and contents.

## Learning Outcomes

This project demonstrates practical use of:

- Python strings and lists.
- Dictionaries and conditional statements.
- For loops.
- Functions and return values.
- File handling.
- CSV reading and writing.
- Sorting and lambda expressions.
- Command-line argument parsing with argparse.
- pathlib.
- Automated testing with pytest.

## Disclaimer

The sample authentication records are synthetic and intended for educational purposes only.