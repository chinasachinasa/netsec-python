device_name = "R1"
expected_device = "R1"

assert device_name == expected_device

print("Test passed")


#function and test

def check_device_status(status):
    return status == "Online"
result = check_device_status("Online")
assert result == True
print("Device status test passed")