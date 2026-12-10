import random

statuses = ["Success", "Failed"]

result = random.choice(statuses)
results = random.choices(statuses, k=5)

print(result)
print(results)

#using random.randint to generate a random integer between 1 and 10
attempts = random.randint(1, 10)

print(attempts)

for attempt in range(5):
    status = random.choice(statuses)
    print(status)


#exercise 1

valid_statuses = ["Online", "Offline", "Maintenance"]
tries = random.choice(valid_statuses)
print(tries)

new_result = random.randint(1, 50)
print(new_result)
