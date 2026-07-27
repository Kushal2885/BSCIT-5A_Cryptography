# WRITE A PROGRAM TO FIND HASH BY "SHA-256" ALGORITHMS

import hashlib

text = input("Enter message to create HASH value:")
SHA256_hash = hashlib.sha256(text.encode()).hexdigest()
print("MD5 HASH:", SHA256_hash)
