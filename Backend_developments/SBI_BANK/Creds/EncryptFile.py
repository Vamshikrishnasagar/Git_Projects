from cryptography.fernet import Fernet

key = b'Q6qTOSsqwLd1QX1iJyljxCVjmYTyyHMVcAeaIDBWqlE='
cipher = Fernet(key)

username = cipher.encrypt(b"sa")
password = cipher.encrypt(b"Vamshi@1403_$B!")
server = cipher.encrypt(b"localhost\\SQLEXPRESS")
database_name = cipher.encrypt(b"master")

print(username)
print(password)
print(server)
print(database_name)
