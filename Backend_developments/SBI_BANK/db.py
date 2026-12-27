import pyodbc
from Creds import DecryptFile

def get_connection():

    conn = pyodbc.connect(
        "DRIVER={ODBC DRIVER 17 for SQL Server};"
        f"SERVER={DecryptFile.db_server_name};"
        f"DATABASE=BANKS;"
        f"UID={DecryptFile.db_user};"
        f"PWD={DecryptFile.db_pass};"
    )

    return conn