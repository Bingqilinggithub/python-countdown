#!/usr/bin/env python3
import time

user = int(input("Enter a number in a seconds: "))


for i in range(user, 0, -1):
	second = i % 60
	minutes = (i // 60) % i
	time.sleep(1)
	print(f"{minutes:02}:{second:02}")


print(now)
print("working")
