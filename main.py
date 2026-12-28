#!/usr/bin/env python3

import time

# User inputs a data in seconds
user = int(input("Enter a number in a seconds: "))

# Let's assume that the user entered 65
# This code will work: repeat i in range(65 to 1, step=-1)
for i in range(user, 0, -1):
	second = i % 60 #modulo of 65 % 60 is  5
	minutes = (i // 60) % i # My mind just can't understand how the fuck it's working
	time.sleep(1)
	print(f"{minutes:02}:{second:02}")


print(now)
print("working")
