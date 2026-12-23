
import csv

from p1_practice import (
    count_failed_logins,
    get_top_failed_ips,
    write_report_csv
)


def test_count_failed_logins():
    results = count_failed_logins("sample_auth.txt")

    assert results["192.168.1.10"] == 11
    assert results["10.0.0.15"] == 9
    assert results["192.168.1.20"] == 7


def test_get_top_failed_ips():
    failed_counts = {
        "192.168.1.10": 11,
        "10.0.0.15": 9,
        "172.16.0.5": 6,
        "192.168.1.20": 7
    }

    results = get_top_failed_ips(failed_counts, 3)

    assert results == [
        ("192.168.1.10", 11),
        ("10.0.0.15", 9),
        ("192.168.1.20", 7)
    ]


def test_write_report_csv(tmp_path):
    results = [
        ("192.168.1.10", 11),
        ("10.0.0.15", 9)
    ]

    output_file = tmp_path / "report.csv"

    write_report_csv(results, output_file)

    with output_file.open(newline="") as file:
        rows = list(csv.reader(file))

    assert rows == [
        ["IP Address", "Failed Attempts"],
        ["192.168.1.10", "11"],
        ["10.0.0.15", "9"]
    ]
