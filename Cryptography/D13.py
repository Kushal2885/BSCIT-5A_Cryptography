# WRITE A PROGRAM TO ENCRYPT MESSAGE BY RAIL FENCE CIPHER

from pycipher import Railfence

plaintext = input("Enter Message: ")
rails = int(input("Enter number of rails: "))

ciphertext = cipher.encipher(plaintext)
print("Encrypted:", ciphertext)

decrypted = cipher.decipher(ciphertext)
print("Decrypted: ", decrypted)