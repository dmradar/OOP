
import tkinter as tk

root = tk.Tk()
root.geometry("400x300")
root.title("Krāsu mainītājs")
root.config(bg = "#A7988B")

tk.Label(root, text="Ievadi krāsas nosaukumu priekš fona", bg = "#A7988B").pack()

tk.Label(root, text="Ievadi krāsas nosaukumu: ").pack()
ievade = tk.Entry(root)
ievade.pack()


root.mainloop() 