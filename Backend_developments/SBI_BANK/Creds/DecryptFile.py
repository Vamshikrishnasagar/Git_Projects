from cryptography.fernet import Fernet
from Creds.encrypted_config import ENC_PASS, ENC_USER, ENC_SERVER, ENC_DATABASE_NAME

KEY = b'Q6qTOSsqwLd1QX1iJyljxCVjmYTyyHMVcAeaIDBWqlE='
cipher = Fernet(KEY)

db_user = cipher.decrypt(ENC_USER).decode()
db_pass = cipher.decrypt(ENC_PASS).decode()
db_server_name = cipher.decrypt(ENC_SERVER).decode()
db_database_name = cipher.decrypt(ENC_DATABASE_NAME).decode()