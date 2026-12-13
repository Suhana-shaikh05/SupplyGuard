import hashlib

password = "test123"
hashed = hashlib.md5(password.encode()).hexdigest()
