# WRITE A PROGRAM TO FIND HASH BY "SHA-512" ALGORITHMS

import hashlib

text = input("Enter message to create HASH value:")
SHA512_hash = hashlib.sha512(text.encode()).hexdigest()
print("MD5 HASH:", SHA512_hash)
