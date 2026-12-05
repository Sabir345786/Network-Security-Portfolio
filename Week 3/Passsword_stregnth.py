import hashlib
import bcrypt

password = "TestPassword123!"

md5_hash = hashlib.md5(password.encode()).hexdigest()

sha256_hash = hashlib.sha256(password.encode()).hexdigest()

bcrypt_hash = bcrypt.hashpw(
    password.encode(),
    bcrypt.gensalt()
)

print("Test password:", password)
print("MD5:", md5_hash)
print("SHA-256:", sha256_hash)
print("bcrypt:", bcrypt_hash.decode())

correct = bcrypt.checkpw(
    password.encode(), bcrypt_hash
)

incorrect = bcrypt.checkpw(
    b"WrongPassword", bcrypt_hash
)

print("Correct password:", correct)
print("Incorrect password:", incorrect)
