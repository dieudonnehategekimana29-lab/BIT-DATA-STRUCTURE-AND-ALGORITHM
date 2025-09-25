import array

# ========== INTEGERS ==========
print("=== INTEGERS (Event Registration Log) ===\n\n")

registrations = [45, 60, 30, 75, 90]  # number of registrations for different events
total = sum(registrations)
average = total / len(registrations)
minimum = min(registrations)
maximum = max(registrations)

print("Registrations:", registrations)
print("Total:", total)
print("Average:", average)
print("Minimum:", minimum)
print("Maximum:", maximum)


# ========== STRINGS ==========
print("\n\n=== STRINGS (Formatted Report) ===\n\n")

report = f"Total registrations recorded: {total}"
summary = f"The average number of registrations per event is {average:.2f}"

print(report)
print(summary)


# ========== BOOLEANS ==========
print("\n\n=== BOOLEANS (Threshold Check) ===\n\n")

threshold = 50
if (average > threshold) and (maximum > threshold):
    print("Status: Above Standard")
else:
    print("Status: Below Standard")


# ========== LISTS ==========
print("\n\n=== LISTS (Event Names) ===\n\n")

events = ["Tech Summit", "Workshop A", "Workshop B", "Hackathon"]
print("Original List:", events)

# Add new event
events.append("AI Bootcamp")
# Remove event if it contains 'B'
events = [e for e in events if "B" not in e]
# Sort
events.sort()

print("Modified List:", events)


# ========== ARRAYS ==========
print("\n\n=== ARRAYS (Numeric Subset) ===\n\n")

arr = array.array('i', [45, 60, 30])  # fixed-size subset
arr_sum = sum(arr)
list_sum = sum(registrations)


print("Array Elements:", arr.tolist())
print("Sum of Array:", arr_sum)
print("Sum of Registrations List:", list_sum)


# ========== DICTIONARIES ==========
print("\n\n=== DICTIONARIES (Event Records) ===\n\n")

records = [
    {"id": 1, "name": "Tech Summit", "value": 45},
    {"id": 2, "name": "Workshop A", "value": 60},
    {"id": 3, "name": "Workshop B", "value": 30},
]

# Update one record
records[1]["value"] = 65  # update Workshop A value
# Delete one record
records = [rec for rec in records if rec["id"] != 3]
# Compute total values
total_value = sum(rec["value"] for rec in records)

print("Updated Records:", records)
print("Total Value of Registrations:", total_value)
