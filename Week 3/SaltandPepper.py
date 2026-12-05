import hashlib
import os

password = b"user123password"

# Without salt
hash1 = hashlib.sha256(password).hexdigest()
hash2 = hashlib.sha256(password).hexdigest()

print("WITHOUT SALT")
print("Hash 1:", hash1)
print("Hash 2:", hash2)
print("Hashes match:", hash1 == hash2)

# With salt
salt1 = os.urandom(16)
salt2 = os.urandom(16)

salted_hash1 = hashlib.sha256(
    salt1 + password
).hexdigest()

salted_hash2 = hashlib.sha256(
    salt2 + password
).hexdigest()

print("\nWITH SALT")
print("Hash 1:", salted_hash1)
print("Hash 2:", salted_hash2)
print("Hashes match:", salted_hash1 == salted_hash2)

# With salt and pepper
pepper = os.urandom(32)

peppered_hash = hashlib.sha256(
    salt1 + password + pepper
).hexdigest()

print("\nWITH SALT AND PEPPER")
print("Peppered hash:", peppered_hash)
print("Pepper is not displayed.")
