import re

log_entry = "Failed login from 192.168.1.10 and 10.0.0.15"

#result = re.search("Failed", log_entry)
result = re.search(r"\d+", log_entry)
ip_address = re.findall(r"\d+", log_entry)
ip_address = re.findall(r"\d+\.\d+\.\d+\.\d+", log_entry)

print(result)
print(ip_address)

#using .group() to extract the matched string
if result:
    print(result.group())
else:
    print("No match found")



#exercise 1

logs = [
    "Failed login from 192.168.1.10",
    "Successful login from 10.0.0.15",
    "Failed login from 172.16.0.5",
    "Successful login from 192.168.1.20"
]


for log in logs:
    match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", log)
    #match = re.search(r"Failed", log)

    if match:
        print("Match found in log:", log)
        print("Matched text:", match.group())
        print(match.group(1))
    else:
        print("No match found in log:", log)