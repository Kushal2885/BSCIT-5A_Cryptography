#WRITE A PROGRAM TO FIND HASH VALUE BY "SHA-1" ALGORITHM

import hashlib

text = input("Enter message to create HASH value:")
SHA1_hash = hashlib.sha1(text.encode()).hexdigest()
print("SHA-1 HASH:", SHA1_hash)

