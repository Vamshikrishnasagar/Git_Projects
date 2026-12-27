import pyodbc
import customtkinter as ctk
from tkinter import messagebox
from Creds import DecryptFile

# ---------------- DB CONNECTION ---------------- #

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

        self.name = name
        self.balance = result[0][0]
        self.transactions = []

    def deposit(self, amount):

        if amount <= 0:
            return "Invalid amount"

        self.balance += amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version=?
        WHERE optname=?
        """, (self.balance, self.name))

        conn.commit()

        self.transactions.append(f"Deposited ₹{amount}")

        return "Deposit successful"

    def withdraw(self, amount):

        if amount <= 0:
            return "Invalid amount"

        if amount > self.balance:
            return "Insufficient funds"

        self.balance -= amount

        cursor.execute("""
        UPDATE [master].[dbo].[MSreplication_options]
        SET minor_version=?
        WHERE optname=?
        """, (self.balance, self.name))

        conn.commit()

        self.transactions.append(f"Withdrawn ₹{amount}")

        return "Withdrawal successful"


# ---------------- GUI ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BankApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("TBT Bank")
        self.geometry("600x450")

        self.user = None

        self.show_login()

    # -------- LOGIN -------- #

    def show_login(self):

        self.clear()

        title = ctk.CTkLabel(self, text="TBT Bank Login", font=("Arial", 30))
        title.pack(pady=40)

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Enter Username")
        self.username_entry.pack(pady=20)

        login_btn = ctk.CTkButton(self, text="Login", command=self.login)
        login_btn.pack(pady=10)

    def login(self):

        name = self.username_entry.get()

        try:

            self.user = TBTBank(name)

            self.show_dashboard()

        except:
            messagebox.showerror("Error", "User not found")

    # -------- DASHBOARD -------- #

    def show_dashboard(self):

        self.clear()

        title = ctk.CTkLabel(self, text="Dashboard", font=("Arial", 26))
        title.pack(pady=20)

        self.balance_label = ctk.CTkLabel(
            self,
            text=f"Balance: ₹{self.user.balance}",
            font=("Arial", 20)
        )

        self.balance_label.pack(pady=10)

        self.amount_entry = ctk.CTkEntry(self, placeholder_text="Enter amount")
        self.amount_entry.pack(pady=10)

        deposit_btn = ctk.CTkButton(self, text="Deposit", command=self.deposit)
        deposit_btn.pack(pady=5)

        withdraw_btn = ctk.CTkButton(self, text="Withdraw", command=self.withdraw)
        withdraw_btn.pack(pady=5)

        history_btn = ctk.CTkButton(self, text="Transaction History", command=self.history)
        history_btn.pack(pady=5)

        logout_btn = ctk.CTkButton(self, text="Logout", fg_color="red", command=self.show_login)
        logout_btn.pack(pady=20)

    # -------- ACTIONS -------- #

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

        self.balance_label.configure(
            text=f"Balance: ₹{self.user.balance}"
        )

    def history(self):

        win = ctk.CTkToplevel(self)

        win.title("Transactions")

        label = ctk.CTkLabel(win, text="Transaction History", font=("Arial", 20))
        label.pack(pady=10)

        for t in self.user.transactions:
            ctk.CTkLabel(win, text=t).pack()

    # -------- UTIL -------- #

    def clear(self):

        for widget in self.winfo_children():
            widget.destroy()


# ---------------- RUN APP ---------------- #

app = BankApp()
app.mainloop()