import sys
import pyodbc
import logging
from Creds import DecryptFile
import smtplib
from email.message import EmailMessage
from datetime import datetime
import os


def send_log_email():
    try:
        sender_email = DecryptFile.email
        receiver_email = 'raheem.shaik.1208@gmail.com'

        app_password = "pwqxkmzjbovcfoye"
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        subject = f"SBI ATM TRANSACITION LOGS - {now}"
        body = """Dear Admin,
This mail is triggered from the python atm_transaction code.

PFA.
"""

        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(body)

        # Attach log file
        log_file = "bank.log"

        if os.path.exists(log_file):
            with open(log_file, "rb") as f:
                file_data = f.read()
                file_name = os.path.basename(log_file)

            msg.add_attachment(
                file_data,
                maintype="application",
                subtype="octet-stream",
                filename=file_name
            )
        else:
            print("Log file not found!")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender_email, app_password)
            smtp.send_message(msg)

        print("Log email sent successfully!")

    except Exception as e:
        print(f"Failed to send email: {e}")

# ------------------ LOGGING SETUP ------------------ #
logging.basicConfig(
    filename="bank.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_event(level, message):
    if level == "info":
        logging.info(message)
    elif level == "warning":
        logging.warning(message)
    elif level == "error":
        logging.error(message)

# ------------------ DATABASE CONNECTION ------------------ #
db_name = "BANKS"
server = DecryptFile.db_server_name
user_name = DecryptFile.db_user
pwd = DecryptFile.db_pass

conn = pyodbc.connect(
    "DRIVER={ODBC DRIVER 17 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={db_name};"
    f"UID={user_name};"
    f"PWD={pwd};"
)

cursor = conn.cursor()

# ------------------ ACCOUNT CREATION ------------------ #
def create_account():
    name = input("Enter your name: ").strip().lower()

    result = cursor.execute(
        "SELECT customer_name FROM SBI_Bank WHERE customer_name=?",
        (name,)
    ).fetchone()

    if result:
        print("Account already exists.")
        log_event("warning", f"Duplicate account attempt: {name}")
        return

    cursor.execute(
        "INSERT INTO SBI_Bank (customer_name, balance) VALUES (?, ?)",
        (name, 0.0)
    )

    conn.commit()

    print("Account created successfully!")
    log_event("info", f"Account created: {name}")

# ------------------ BANK CLASS ------------------ #
class SBI_BANK:

    def __init__(self, name):
        result = cursor.execute(
            "SELECT balance FROM SBI_Bank WHERE customer_name=?",
            (name,)
        ).fetchone()

        if result is None:
            log_event("error", f"Login failed - user not found: {name}")
            raise ValueError("Customer not found")

        self.__name = name
        self.__balance = float(result[0])

    def check_balance(self):
        log_event("info", f"{self.__name} checked balance")
        return f"Your Current Balance: ₹{self.__balance:.2f}"

    def has_balance(self):
        return self.__balance > 0

    def deposit(self, amount):
        if amount <= 0:
            log_event("warning", f"Invalid deposit by {self.__name}: {amount}")
            return "Deposit amount must be greater than 0."

        self.__balance += amount

        cursor.execute(
            "UPDATE SBI_Bank SET balance=? WHERE customer_name=?",
            (self.__balance, self.__name)
        )
        conn.commit()

        log_event("info", f"{self.__name} deposited ₹{amount}. Balance: ₹{self.__balance}")
        return f"Deposit successful. Your new balance is: ₹{self.__balance:.2f}"

    def withdrawal(self, amount):
        if amount <= 0:
            log_event("warning", f"Invalid withdrawal by {self.__name}: {amount}")
            return "Withdrawal amount must be greater than 0."

        if amount > self.__balance:
            log_event("warning", f"Insufficient funds: {self.__name} tried ₹{amount}")
            return "Insufficient funds."

        self.__balance -= amount

        cursor.execute(
            "UPDATE SBI_Bank SET balance=? WHERE customer_name=?",
            (self.__balance, self.__name)
        )
        conn.commit()

        log_event("info", f"{self.__name} withdrew ₹{amount}. Balance: ₹{self.__balance}")
        return f"Withdrawal successful. Your new balance is: ₹{self.__balance:.2f}"


def main():
    try:
        while True:
            print("\nWelcome to SBI Bank")
            print("1. Create Account")
            print("2. Login")
            print("3. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                create_account()

            elif choice == "2":
                customer_name = input("Enter your name: ").strip().lower()

                try:
                    user = SBI_BANK(customer_name)
                    log_event("info", f"User logged in: {customer_name}")
                except ValueError:
                    print("Customer not found.")
                    continue

                while True:
                    print("\nPlease select an option:")
                    print("1. Check account balance")
                    print("2. Deposit money")
                    print("3. Withdraw money")
                    print("4. Logout")

                    option = input("Enter your choice: ")

                    if option == "1":
                        print(user.check_balance())

                    elif option == "2":
                        try:
                            amount = float(input("Enter amount to deposit: "))
                            print(user.deposit(amount))
                        except ValueError:
                            print("Invalid amount.")
                            continue

                    elif option == "3":
                        if not user.has_balance():
                            print("Insufficient funds. Your balance is 0.")
                        else:
                            try:
                                amount = float(input("Enter amount to withdraw: "))
                                print(user.withdrawal(amount))
                            except ValueError:
                                print("Invalid amount.")
                                continue

                    elif option == "4":
                        print("Logged out successfully.")
                        log_event("info", f"User logged out: {customer_name}")
                        break

                    else:
                        print("Invalid choice.")

            elif choice == "3":
                print("Thank you for using SBI Bank.")
                log_event("info", "Application closed by user")
                break

            else:
                print("Invalid choice.")

    except Exception as e:
        log_event("error", f"Unexpected error: {str(e)}")

    finally:
        cursor.close()
        conn.close()
        log_event("info", "Database connection closed")

        # 🔥 SEND EMAIL HERE (after script stops)
        send_log_email()

# ------------------ ENTRY POINT ------------------ #
if __name__ == "__main__":
    main()