import sys

if len(sys.argv) == 2:
    temp = float(sys.argv[1])
else:
    temp = 25

if temp < 15:
    status = "Cold"
elif temp <= 30:
    status = "Normal"
else:
    status = "Hot"

print("Temperature:",temp,"°C")
print("Status:",status)
