import pyodbc
import tkinter as tk
from tkinter import messagebox
from Creds import DecryptFile


username = DecryptFile.db_user
password = DecryptFile.db_pass

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost\\SQLEXPRESS;'
    'DATABASE=master;'
    f'UID={username};'
    f'PWD={password};'
)

cursor = conn.cursor()


class TBTBank:

    def __init__(self, name):

        balance = cursor.execute(
            "Select [minor_version] from [master].[dbo].[MSreplication_options] where optname = ?", (name,)
        )

        result = balance.fetchall()

        self.__name = name
        self.__acct_balance = result[0][0]

    def get_acct_balance(self):
        return self.__acct_balance

    def deposit_amount(self, amount):

        if amount <= 0:
            return "Deposit must be greater than 0"

        self.__acct_balance += amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version = ?
        WHERE optname = ?
        """, (self.__acct_balance, self.__name))

        conn.commit()

        return f"Deposit successful. Balance: {self.__acct_balance}"

    def withdraw_amount(self, amount):

        if amount <= 0:
            return "Withdrawal must be greater than 0"

        if amount > self.__acct_balance:
            return "Insufficient funds"

        self.__acct_balance -= amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version = ?
        WHERE optname = ?
        """, (self.__acct_balance, self.__name))

        conn.commit()

        return f"Withdrawal successful. Balance: {self.__acct_balance}"


# ---------------- GUI ---------------- #

user = None


def login():

    global user

    name = username_entry.get()

    try:
        user = TBTBank(name)
        balance_label.config(text=f"Balance: {user.get_acct_balance()}")
        messagebox.showinfo("Login", "Login successful")

    except:
        messagebox.showerror("Error", "User not found")


def check_balance():

    if user:
        balance_label.config(text=f"Balance: {user.get_acct_balance()}")


def deposit():

    if user:

        try:
            amount = int(amount_entry.get())
            result = user.deposit_amount(amount)
            messagebox.showinfo("Deposit", result)
            balance_label.config(text=f"Balance: {user.get_acct_balance()}")

        except:
            messagebox.showerror("Error", "Invalid amount")


def withdraw():

    if user:

        try:
            amount = int(amount_entry.get())
            result = user.withdraw_amount(amount)
            messagebox.showinfo("Withdraw", result)
            balance_label.config(text=f"Balance: {user.get_acct_balance()}")

        except:
            messagebox.showerror("Error", "Invalid amount")


# GUI Window
root = tk.Tk()
root.title("SBI Bank")
root.geometry("400x800")

tk.Label(root, text="SBI Bank", font=("Arial", 18)).pack(pady=10)

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Button(root, text="Login", command=login).pack(pady=5)

balance_label = tk.Label(root, text="Balance: ")
balance_label.pack(pady=10)

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Button(root, text="Deposit", command=deposit).pack(pady=5)

tk.Button(root, text="Withdraw", command=withdraw).pack(pady=5)

tk.Button(root, text="Check Balance", command=check_balance).pack(pady=5)

tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()