
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.geometry("250x300")
root.title("Kalkulators")

tk.Label(root, text="Ievadi dalāmo: ").pack()
ievade1 = tk.Entry(root)
ievade1.pack()

tk.Label(root, text="Ievadi dalītāju: ").pack()
ievade2 = tk.Entry(root)
ievade2.pack()

def rezultats():
    try:
        sk1 = float(ievade1.get())
        sk2 = float(ievade2.get())
        sum = sk1/sk2
    except ValueError:
        messagebox.showwarning("Bridinājums!", "Lūdzu ievadi skaitli!")
    except ZeroDivisionError:
        messagebox.showerror("Kļūda!", "Nevar dalīt ar 0")
    messagebox.showinfo("Rezultāts", f"Atbilde: {sum}")

rezultata_poga = tk.Button(root, text="Dalīt", command=rezultats)
rezultata_poga.pack()

attels_objekts = tk.PhotoImage(file='math.gif')
attela_konteineris = tk.Label(root, image=attels_objekts)
attela_konteineris.image = attels_objekts
attela_konteineris.pack(pady=20)

root.mainloop()