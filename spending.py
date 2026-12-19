name = input("what is your name? ").strip().title()

morningTransport = int(input("What is your transportation fare to go in the morning? "))

eveningTransport = int(input("What is your transportation fare to go in the evening? "))

lunchmoney = int(input("How much do you spend on lunch? "))

dailyUtility = int(input("How much do you spend daily on aitrime / data? "))

total = morningTransport + eveningTransport + lunchmoney + dailyUtility

print (f"Hello, {name}!")

print (f"Transport today: {morningTransport + eveningTransport}")

print (f"Lunch today: {lunchmoney}")

print (f"Airtime + Data today: {dailyUtility}")

print (f"Total today: {total}")

print (f"If you spend like this for 5 days: {total * 5}")

print (f"If you spend like this for 20 days: {total * 20}")

