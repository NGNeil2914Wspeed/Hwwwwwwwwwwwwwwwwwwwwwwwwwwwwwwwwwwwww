import tkinter as tk
from datetime import date

root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

tk.Label(root, text="Date").pack(pady=5)
date_entry = tk.Entry(root)
date_entry.pack()

tk.Label(root, text="Month").pack(pady=5)
month_entry = tk.Entry(root)
month_entry.pack()

tk.Label(root, text="Year").pack(pady=5)
year_entry = tk.Entry(root)
year_entry.pack()

result = tk.Label(root, text="")
result.pack(pady=10)

def calculate_age():
    try:
        day = int(date_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = date.today()

        age = today.year - year

        if (today.month, today.day) < (month, day):
            age -= 1

        result.config(text=f"Your age is {age} years")
    except:
        result.config(text="Invalid date")

bam = tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

root.mainloop()