numbers = [1, 2, 3, 5,6, 7, 8, 9]

start = min(numbers)
end = max(numbers)

for i in range(start, end + 1):
    if i not in numbers:
        print("Missing number:", i)