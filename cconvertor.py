import requests
import tkinter as tk
from tkinter import ttk, messagebox

# Function to get exchange rates
def get_exchange_rate(from_currency, to_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    try:
        response = requests.get(url)
        data = response.json()
        return data['rates'].get(to_currency, None)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch exchange rates: {e}")
        return None

# Function to perform currency conversion
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_currency = from_currency_combo.get()
        to_currency = to_currency_combo.get()
        
        if from_currency == to_currency:
            messagebox.showwarning("Warning", "Please select different currencies.")
            return
        
        rate = get_exchange_rate(from_currency, to_currency)
        if rate:
            converted_amount = round(amount * rate, 2)
            result_label.config(text=f"{amount} {from_currency} = {converted_amount} {to_currency}", fg="green")
            
            # Country-specific notes
            country_notes = {
                "INR": "India: Consider local forex charges when exchanging currencies. \n  1 USD = 87.127041 INR",
                "USD": "USA: Exchange rates fluctuate daily; check before travel.  \n  1 USD = 87.127041 INR",
                "EUR": "Europe: Different countries may have additional currency fees. \n  1 Euro = 95 INR",
                "GBP": "UK: Some banks may charge conversion fees \n  1 Pound sterling = 112.66 INR",
                "CAD": " 1 Canadian Dollar = 60.49 INR ",
                "AUD": "1 Australian Dollar =54.82 INR",
                "JPY": "1 Japanese Yen = 0.59 INR"
            }
            note_label.config(text=country_notes.get(to_currency, ""))
        else:
            messagebox.showerror("Error", "Invalid currency selection or exchange rate unavailable.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

# GUI setup
root = tk.Tk()
root.title("Currency Converter")
root.state('zoomed')  # Maximize window
root.configure(bg="#e3f2fd")

# Header
header = tk.Label(root, text="💱 Currency Converter", font=("Arial", 24, "bold"), bg="#1565c0", fg="white", pady=10)
header.pack(fill="x")

# Frame for input fields
frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20, bd=2, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center")

# Amount input
tk.Label(frame, text="Amount:", font=("Arial", 14, "bold"), bg="#ffffff").grid(row=0, column=0, pady=10, padx=10, sticky="w")
amount_entry = tk.Entry(frame, font=("Arial", 14), width=20)
amount_entry.grid(row=0, column=1, pady=10, padx=10)

# From currency
tk.Label(frame, text="From:", font=("Arial", 14, "bold"), bg="#ffffff").grid(row=1, column=0, pady=10, padx=10, sticky="w")
from_currency_combo = ttk.Combobox(frame, values=["USD", "EUR", "GBP", "INR", "CAD", "AUD", "JPY"], font=("Arial", 14))
from_currency_combo.grid(row=1, column=1, pady=10, padx=10)
from_currency_combo.set("USD")

# To currency
tk.Label(frame, text="To:", font=("Arial", 14, "bold"), bg="#ffffff").grid(row=2, column=0, pady=10, padx=10, sticky="w")
to_currency_combo = ttk.Combobox(frame, values=["USD", "EUR", "GBP", "INR", "CAD", "AUD", "JPY"], font=("Arial", 14))
to_currency_combo.grid(row=2, column=1, pady=10, padx=10)
to_currency_combo.set("INR")

# Convert button
tk.Button(frame, text="Convert", command=convert_currency, font=("Arial", 14, "bold"), bg="#4CAF50", fg="white", padx=10, pady=5).grid(row=3, column=0, columnspan=2, pady=20)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 18, "bold"), bg="#e3f2fd", fg="black")
result_label.pack(pady=10)

# Country-specific notes
note_label = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="#e3f2fd", fg="#333")
note_label.pack(pady=5)

root.mainloop()
