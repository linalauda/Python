# range(7) yields 0, 1, 2, 3, 4, 5, 6 (the stop value 7 is excluded)
highest = None

for number in range(7):
    print(number)
    highest = number  # keep track of the last value processed

print("Highest number processed:", highest)  # Output: 6q