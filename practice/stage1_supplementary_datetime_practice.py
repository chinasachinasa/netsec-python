from datetime import datetime, timedelta


current_time = datetime.now()

print(current_time)
print(current_time.year)
print(current_time.month)
print(current_time.day)
print(current_time.hour)
print(current_time.minute)
print(current_time.second)


#formating datetime using strftime()
formatted_time = current_time.strftime("%d-%m-%Y %H:%M:%S")
print(formatted_time)

time_difference = timedelta(minutes=5)

print(time_difference)



login_time = datetime(2026, 12, 14, 10, 0, 0)

time_limit = timedelta(minutes=10)

expiry_time = login_time + time_limit
previous_time = login_time - time_limit

print("Login time:", login_time)
print("Expiry time:", expiry_time)
print("Previous time:", previous_time)


#to know the difference between two datetime objects, we can subtract them
failed_login = datetime(2026, 12, 14, 10, 0, 0)

successful_login = datetime(2026, 12, 14, 10, 7, 30)

time_difference = successful_login - failed_login

print("Time between events:", time_difference)



#Practical network security example




failed_login = datetime(2026, 12, 14, 10, 0, 0)

successful_login = datetime(2026, 12, 14, 10, 7, 30)

time_difference = successful_login - failed_login

alert_window = timedelta(minutes=5)

if time_difference <= alert_window:
    print("ALERT: Login occurred within 5 minutes")
else:
    print("No alert: Login occurred after 5 minutes")

print("Time difference:", time_difference)



#Exercise 2:Detect login attempts within five minutes

# Exercise 2: Detect login attempts within five minutes

from datetime import datetime, timedelta


# 1. Define the starting timestamp
failed_login = datetime(2026, 12, 14, 10, 0, 0)


# 2. Create a list of login events
login_events = [
    datetime(2026, 12, 14, 10, 2, 0),
    datetime(2026, 12, 14, 10, 7, 0),
    datetime(2026, 12, 14, 10, 4, 0),
    datetime(2026, 12, 14, 9, 58, 0)
]


# 3. Define the five-minute alert window
alert_window = timedelta(minutes=5)


# 4. Examine each login event
for current_event in login_events:

    # Calculate the time difference
    time_difference = current_event - failed_login

    # 5. Check whether the event occurred
    #    between the failed login and five minutes afterward
    if timedelta(0) <= time_difference <= alert_window:

        print(
            "ALERT: Login occurred within 5 minutes:",
            current_event
        )

    else:

        print(
            "No alert: Login occurred outside the 5-minute window:",
            current_event
        )

    # 6. Display the time difference
    print("Time difference:", time_difference)
    print("-" * 50)



#using strptime() to convert string to datetime object
login_time = "2026-12-14 10:05:30"

converted_time = datetime.strptime(
    login_time,
    "%Y-%m-%d %H:%M:%S"
)

print(converted_time)
print(type(converted_time))

#Exercise 3: Convert string to datetime object and check if it is within 5 minutes of a failed login

firewall_log_time = "2026-12-14 14:35:20"
converted_time = datetime.strptime(firewall_log_time, "%Y-%m-%d %H:%M:%S")
print("Converted time:", converted_time)
print(type(converted_time))



#Final datetime exercise: Parse security log timestamps

firewall_logs = [
    "Failed login from 192.168.1.10 at 2026-12-14 10:05:30",
    "Successful login from 192.168.1.15 at 2026-12-14 10:08:45",
    "Failed login from 10.0.0.5 at 2026-12-14 10:12:10",
]

for log in firewall_logs:

    # Step 1: Separate the log message from the timestamp
    parts = log.split(" at ")

    # Step 2: Extract the timestamp
    timestamp_string = parts[1]

    # Step 3: Convert the timestamp string into a datetime object
    converted_time = datetime.strptime(
        timestamp_string,
        "%Y-%m-%d %H:%M:%S"
    )

    # Step 4: Display the converted timestamp
    print("Converted timestamp:", converted_time)


