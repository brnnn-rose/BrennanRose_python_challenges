def caesar_cipher(text, shift):
    encrypted_text = ""

    for char in text:

        if char.isalpha():

            if char.isupper():
                base = ord('A')

            else:
                base = ord('a')

            shifted = (ord(char) - base + shift) % 26 + base

            encrypted_text += chr(shifted)

        else:
            encrypted_text += char

    return encrypted_text

print(caesar_cipher("Hello, World", 5))