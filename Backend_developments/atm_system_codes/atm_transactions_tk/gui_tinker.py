import pyodbc
import tkinter as tk
from tkinter import messagebox
from Creds import DecryptFile

# ---------------- DATABASE ---------------- #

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

# ---------------- BANK CLASS ---------------- #

class TBTBank:

    def __init__(self, name):

        balance = cursor.execute(
            "SELECT [minor_version] FROM [master].[dbo].[MSreplication_options] WHERE optname=?",
            (name,)
        )

        result = balance.fetchall()

        if not result:
            raise Exception("User not found")

        self.__name = name
        self.__acct_balance = result[0][0]
        self.transactions = []

    def get_balance(self):
        return self.__acct_balance

    def deposit(self, amount):

        if amount <= 0:
            return "Deposit must be greater than 0"

        self.__acct_balance += amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version=?
        WHERE optname=?
        """, (self.__acct_balance, self.__name))

        conn.commit()

        self.transactions.append(f"Deposited {amount}")

        return f"Deposited {amount}"

    def withdraw(self, amount):

        if amount <= 0:
            return "Amount must be greater than 0"

        if amount > self.__acct_balance:
            return "Insufficient funds"

        self.__acct_balance -= amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version=?
        WHERE optname=?
        """, (self.__acct_balance, self.__name))

        conn.commit()

        self.transactions.append(f"Withdrawn {amount}")

        return f"Withdrawn {amount}"


# ---------------- GUI ---------------- #

class BankGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("TBT Bank")
        self.root.geometry("500x400")

        self.user = None

        self.login_screen()

    # ---------- LOGIN SCREEN ---------- #

    def login_screen(self):

        self.clear_window()

        tk.Label(self.root, text="TBT Bank Login", font=("Arial", 20)).pack(pady=20)

        tk.Label(self.root, text="Username").pack()

        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=10)

        tk.Button(
            self.root,
            text="Login",
            bg="green",
            fg="white",
            width=15,
            command=self.login
        ).pack(pady=10)

    def login(self):

        name = self.username_entry.get()

        try:
            self.user = TBTBank(name)
            self.dashboard()

        except:
            messagebox.showerror("Error", "User not found")

    # ---------- DASHBOARD ---------- #

    def dashboard(self):

        self.clear_window()

        tk.Label(self.root, text="TBT Bank Dashboard", font=("Arial", 18)).pack(pady=10)

        self.balance_label = tk.Label(
            self.root,
            text=f"Balance: {self.user.get_balance()}",
            font=("Arial", 14)
        )

        self.balance_label.pack(pady=10)

        tk.Label(self.root, text="Enter Amount").pack()

        self.amount_entry = tk.Entry(self.root)
        self.amount_entry.pack(pady=5)

        tk.Button(
            self.root,
            text="Deposit",
            bg="blue",
            fg="white",
            width=20,
            command=self.deposit
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Withdraw",
            bg="orange",
            fg="white",
            width=20,
            command=self.withdraw
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Transaction History",
            bg="purple",
            fg="white",
            width=20,
            command=self.show_history
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Refresh Balance",
            bg="gray",
            fg="white",
            width=20,
            command=self.refresh_balance
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Logout",
            bg="red",
            fg="white",
            width=20,
            command=self.login_screen
        ).pack(pady=15)

    # ---------- ACTIONS ---------- #

    def deposit(self):

        try:
            amount = float(self.amount_entry.get())

            msg = self.user.deposit(amount)

            messagebox.showinfo("Deposit", msg)

            self.refresh_balance()

        except:
            messagebox.showerror("Error", "Invalid amount")

    def withdraw(self):

        try:
            amount = float(self.amount_entry.get())

            msg = self.user.withdraw(amount)

            messagebox.showinfo("Withdraw", msg)

            self.refresh_balance()

        except:
            messagebox.showerror("Error", "Invalid amount")

    def refresh_balance(self):

        self.balance_label.config(
            text=f"Balance: {self.user.get_balance()}"
        )

    def show_history(self):

        history_window = tk.Toplevel(self.root)

        history_window.title("Transaction History")

        tk.Label(
            history_window,
            text="Transaction History",
            font=("Arial", 16)
        ).pack(pady=10)

        for t in self.user.transactions:
            tk.Label(history_window, text=t).pack()

    # ---------- UTIL ---------- #

    def clear_window(self):

        for widget in self.root.winfo_children():
            widget.destroy()


# ---------------- RUN APP ---------------- #

root = tk.Tk()

app = BankGUI(root)

root.mainloop()