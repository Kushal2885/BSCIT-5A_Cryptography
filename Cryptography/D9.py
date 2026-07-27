# WRITE A PROGRAM TO FIND HASH VALUE BY "MD5" ALGORITHM

import hashlib

text = input("Enter message to create HASH value:")
md5_hash = hashlib.md5(text.encode()).hexdigest()
print("MD5 HASH:", md5_hash)
