def is_palindrome(string):
    word = ""

    for char in string:
        if char.isalnum():
            word += char.lower()

    return word == word[::-1]


user_input = input("please enter a word or phrase to check if it is a palindrome!\n")

print(is_palindrome(user_input))