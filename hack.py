import tkinter as tk
from tkinter import messagebox

def calculate_si():

    try:
        
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())

        if principal < 0 or rate < 0 or time < 0:
            messagebox.showerror("Input Error", "All values must be non-negative.")
            return

        simple_interest = (principal * rate * time) / 100

        result_label.config(text=f"Simple Interest: ${simple_interest:.2f}")

    except ValueError:
        
        messagebox.showerror("Input Error", "Please enter valid numbers for all fields.")
    except Exception as e:
        
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

window = tk.Tk()
window.title("Simple Interest Calculator")

tk.Label(window, text="Principal Amount ($):").grid(row=0, column=0, padx=10, pady=5, sticky='w')
principal_entry = tk.Entry(window, width=20)
principal_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(window, text="Annual Rate (%):").grid(row=1, column=0, padx=10, pady=5, sticky='w')
rate_entry = tk.Entry(window, width=20)
rate_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(window, text="Time (Years):").grid(row=2, column=0, padx=10, pady=5, sticky='w')
time_entry = tk.Entry(window, width=20)
time_entry.grid(row=2, column=1, padx=10, pady=5)

calculate_button = tk.Button(window, text="Calculate SI", command=calculate_si)
calculate_button.grid(row=3, column=0, columnspan=2, pady=10)

result_label = tk.Label(window, text="Simple Interest: $0.00", font=('Arial', 12, 'bold'))
result_label.grid(row=4, column=0, columnspan=2, pady=10)

window.mainloop()