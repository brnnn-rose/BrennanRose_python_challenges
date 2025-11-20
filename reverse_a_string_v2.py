def reverse_string(string):
    
    reversed_string = ""
    
    for char in string:
      reversed_string = char + reversed_string

    return reversed_string


user_word = input('Please enter a word:\n')

print(reverse_string(user_word))
