def reverse_string(string):

    rstring = string[::-1]

    return rstring


user_word = input('Please enter a word:\n')

print(reverse_string(user_word))
