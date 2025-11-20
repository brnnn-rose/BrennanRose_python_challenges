def find_max(numbers):

    max_number = numbers[0]

    for num in numbers:

        if num > max_number:
            max_number = num
    
    return max_number
        

print(find_max([100,5000,5001,3,78,99]))