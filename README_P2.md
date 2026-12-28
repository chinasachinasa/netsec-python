# P2: Cisco Show IP Interface Brief Parser

## Project Overview

P2 is a Python command-line application that parses Cisco `show ip interface brief` output from a text file.

The program extracts interface information and stores each interface as a dictionary inside a list.

## Features

- Reads Cisco interface output from a text file.
- Extracts interface name, IP address, OK status, method, interface status, and protocol.
- Handles multiword interface statuses such as `administratively down`.
- Skips blank lines, command lines, and column headings.
- Skips malformed lines that do not contain enough fields.
- Accepts an optional input file path through command-line arguments.
- Uses a default sample file when no input path is provided.
- Displays a friendly error message when the input file does not exist.
- Includes automated tests using pytest.

## Project Files

| File | Description |
|---|---|
| `p2_practice.py` | Main parser application |
| `sample_interface_output.txt` | Sample Cisco interface output |
| `test_p2_practice.py` | Automated parser tests |

## Requirements

- Python 3.12 or later
- pytest

## How to Run

Activate the project's virtual environment, then run:

### Use the default input file

```powershell
python p2_practice.py
```

### Specify an input file

```powershell
python p2_practice.py sample_interface_output.txt
```

### Specify an absolute file path

```powershell
python p2_practice.py C:\Temp\P2Test\external_interfaces.txt
```

## Run Tests

```powershell
python -m pytest -v
```

The P2 test suite contains three tests:

1. Normal interface parsing.
2. Multiword interface status parsing.
3. Empty file handling.

## Example Output

```python
[
    {
        'interface': 'GigabitEthernet0/0',
        'ip_address': '192.168.1.1',
        'ok': 'YES',
        'method': 'manual',
        'status': 'up',
        'protocol': 'up'
    }
]
```

## Python Concepts Practised

- Functions and return values
- Lists and dictionaries
- File handling with pathlib
- Reading files line by line
- String methods: `strip()`, `split()`, `join()`, and `endswith()`
- List slicing and negative indexing
- Loops and conditional statements
- `continue`
- Exception handling with `try` and `except`
- Command-line arguments with argparse
- Automated testing with pytest

## Project Status

Implementation and initial testing completed. Final review and Git version control steps are pending.