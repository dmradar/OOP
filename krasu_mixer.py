
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Krāsu mikseris")
root.geometry("300x400")

def paradit_krasu():
    sarkans = s_slidnis.get()
    zals = z_slidnis.get()
    zils = zi_slidnis.get()
    
    hex_kods = f"#{sarkans:02x}{zals:02x}{zils:02x}"
    paraugs.config(bg=hex_kods)
    
    messagebox.showinfo("RGB Vērtības", f"Sarkans: {sarkans}; Zaļš: {zals}; Zils: {zils}")

tk.Label(root, text="Izvēlaties krāsu vērtību (RGB), no 0 - 255:").pack(pady=10)

s_slidnis = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Sarkans (R)")
s_slidnis.pack(pady=5, padx=20, fill='x')

z_slidnis = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Zaļš (G)")
z_slidnis.pack(pady=5, padx=20, fill='x')

zi_slidnis = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, label="Zils (B)")
zi_slidnis.pack(pady=5, padx=20, fill='x')

paraugs = tk.Label(root, width=20, height=5, bg="#000000", fg="white")
paraugs.pack()

poga = tk.Button(root, text="Parādīt krāsu", command=paradit_krasu)
poga.pack()

root.mainloop()