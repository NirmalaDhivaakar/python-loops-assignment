# Name: NirmalaDhivaakar
# Roll Number: iitp_aimltn_2602939
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Assume first value is both highest and lowest initialy 
highest = temperatures[0]
lowest = temperatures[0]

#Loop through each tempertaure
for temp in temperatures:
    if temp > highest:
        highest = temp
    if temp < lowest:
        lowest = temp

print("Highest Temperature:",highest,"°C")
print("Lowest Temperature:",lowest,"°C")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Assume hot_days as zero
hot_days = 0

#Loop through each tempertaure
for temp in temperatures:
    if temp <= 30:
        continue
    hot_days+= 1

print("Hot Days (>30°C):", hot_days)

print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
# Assume hot_days as zero
hot_days = 0

#for loop with day counter
for day in range(len(temperatures)):
    temp = temperatures[day]

    if temp >= 40:
        print(f"Alert! Extreme temperature {temp}°C detected on Day {day + 1}")
        break
    if temp > 30:
        hot_days += 1

print("Hot days before alert:", hot_days)
