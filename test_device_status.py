import pytest


VALID_STATUSES = ["Online", "Offline", "Maintenance", "Rebooting"]
def check_device_status(status):
    return status in VALID_STATUSES


@pytest.mark.parametrize(
    "status, expected",
    [
        ("Online", True),
        ("Offline", True),
        ("Maintenance", True),
        ("Rebooting", True),
        ("Unknown", False),
        ("Disconnected", False),

       
    ]
)
def test_device_status(status, expected):
    result = check_device_status(status)
    assert result == expected