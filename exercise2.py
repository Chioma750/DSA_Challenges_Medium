def move_zeros(numbers):
    while True:
        position = 0
        for num in numbers:
            if num != 0: 
                numbers[position] = num
                position = position + 1

print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([4, 0, 5, 0, 2]))