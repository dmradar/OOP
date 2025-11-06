
import tkinter as tk

root = tk.Tk()
root.geometry("200x150")

def paradi_ievadi():
    teksts.config(text="Tu ierakstiji: " + ievade.get())

tk.Label(root, text="Ieraksti kaut ko: ").pack()

ievade = tk.Entry(root)
ievade.pack()

poga = tk.Button(root, text="Paradi ievadi", command=paradi_ievadi)
poga.pack()

teksts = tk.Label(root, text="")
teksts.pack()

root.mainloop()