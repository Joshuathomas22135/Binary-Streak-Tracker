""" Write a python program to build a Binary Streak Tracker using Python arrays. They will work with binary arrays, count consecutive streaks of 1s, reset the
streak when 0 appears, track the best streak, and use same-direction two pointers with a write pointer to move zeros to the end of an array."""

binaryScores = [1, 1, 0, 1, 1, 1, 1, 0, 1, 1]

print("Binary Array")
print(f"{binaryScores}")
print()

print("Streak counter w/ reset")

currentStreak = 0

for score in binaryScores:
    if score == 1:
        currentStreak += 1
    else:
        currentStreak = 0

    print(f"Score: {score}")
    print(f"Current Streak: {currentStreak}")
print()

print("Best Streak Tracker")

currentStreak = 0
bestStreak = 0

for score in binaryScores:
    if score == 1:
        currentStreak += 1
        bestStreak = max(bestStreak, currentStreak)
    else:
        currentStreak = 0

print(f"Longest Streak (1): {bestStreak}")
print()

print("2 Pointer Same Direction")

numbers = [1, 0, 2, 3, 12, 1, 6]

writePointer = 0

for pointer in range(len(numbers)):
    if numbers[pointer] != 0:
        numbers[writePointer] = numbers[pointer]
        writePointer += 1

print(f"After moving Non Zero values: {numbers}")
print()

print("Write Pointer pattern")

while writePointer < len(numbers):
    numbers[writePointer] = 0
    writePointer += 1

print(f"Final Array moving zeros to end: {numbers}")