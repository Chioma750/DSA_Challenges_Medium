def move_zeros(numbers):
    position = 0
    
    for num in numbers:
        if num != 0: 
            numbers[position] = num
            position = position + 1 

    while position < len(numbers):
        numbers[position] = 0
        position = position + 1
        
    return numbers

print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([4, 0, 5, 0, 2]))