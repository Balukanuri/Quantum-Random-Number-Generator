import tkinter as tk
from quantum_rng import qrng_number
import random

def generate_number():
    bits = qrng_number(16, seed=random.randint(0, 9999))
    decimal_value = int(bits, 2)
    label_bits.config(text=f"Bits: {bits}")
    label_decimal.config(text=f"Integer: {decimal_value}")

root = tk.Tk()
root.title("Quantum Random Number Generator")
root.geometry("400x200")

label_title = tk.Label(root, text="Quantum RNG — Hackathon Edition", font=("Arial", 14, "bold"))
label_title.pack(pady=10)

label_bits = tk.Label(root, text="", font=("Courier", 12))
label_bits.pack()

label_decimal = tk.Label(root, text="", font=("Courier", 12))
label_decimal.pack()

btn = tk.Button(root, text="Generate", font=("Arial", 12), command=generate_number)
btn.pack(pady=10)

root.mainloop()
