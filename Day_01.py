#   Task:
#   Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
#   What do you get if you multiply together the three IDs which appear least often?

from collections import Counter

with open("day_01_input.txt") as f:
    numbers = [int(line) for line in f if line.strip()]

counter = Counter(numbers)
most = 1
least = 1

for num, count in counter.most_common(3):
    most *= num

for num, count in counter.most_common()[:-4:-1]:
    least *= num

print("Most common number:", most)
print("Least common number:", least)
