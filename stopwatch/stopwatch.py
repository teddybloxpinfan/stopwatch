#!/usr/bin/env python3

import time
import os

main = input("""
Press [ENTER] to start the timer!

press CRTL + C to STOP the timer!
""")

timespent = 0

def clear():
	os.system('clear')

while True:
	timespent = timespent + 0.1
	time.sleep(0.1)
	clear()
	print("Your timer lasted for " + str(timespent) + " seconds!")
