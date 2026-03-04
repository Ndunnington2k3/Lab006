alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def vigenere_sq():
    print("|   |", end="") #Using the end function, I feel so fancy
    for letter in alphabet:
        print(f" {letter} |", end="")
    print()
    print("|---|" + "---|" * 26) #Barrier for top of graph
    for i in range(len(alphabet)):
        print(f"| {alphabet[i]} |", end="")
        for j in range(len(alphabet)):
            shifted_letter = alphabet[(i + j) % 26]
            print(f" {shifted_letter} |", end="")
        print()

vigenere_sq()

def letter_to_index(letter, alphabet):
    return alphabet.index(letter)

def index_to_letter(index, alphabet):
    return alphabet[index]

def vigenere_index(key_letter, plaintext_letter, alphabet):
    p_index = letter_to_index(plaintext_letter, alphabet)
    k_index = letter_to_index(key_letter, alphabet)
    cipher_index = (p_index + k_index) % len(alphabet)
    return index_to_letter(cipher_index, alphabet)

def encrypt_vigenere(key, plaintext, alphabet):
    ciphertext = ""
    key_length = len(key)
    for i in range(len(plaintext)):
        plaintext_letter = plaintext[i]
        key_letter = key[i % key_length]
        cipher_letter = vigenere_index(key_letter, plaintext_letter, alphabet)
        ciphertext += cipher_letter
    return ciphertext

key = "DAVINCI"
plaintext = "HELLOWORLD"

encrypted = encrypt_vigenere(key, plaintext, alphabet)
print("Ciphertext:", encrypted)