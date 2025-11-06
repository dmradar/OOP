
import tkinter as tk
# win = tk.Tk()

# win.title("Pirmais logs")
# win.config(bg="#A7988B")
# win.geometry("200x300+1100+100")
# win.minsize(50, 50)
# win.maxsize(500, 500)
# win.resizable(True, True)

# win.mainloop()

# logs = tk.Tk()
# logs.geometry("300x300+1100+100")
# logs.title("Loga elementi")

# teksts_1 = tk.Label(logs, text='''Labie darbi!Dari vienmēr labu!''',
#                     bg = 'green',
#                     fg = 'white',
#                     font =('Arial',10,'bold'),
#                     padx = 50,
#                     pady = 20,
#                     width = 13,
#                     height = 3,
#                     anchor = 'n',
#                     relief = tk.RAISED,
#                     bd = 10,
#                     justify = tk.CENTER
#                     )
# teksts_1.pack()

logs = tk.Tk()
logs.geometry("300x300+1100+100")
logs.title("Loga elementi")

def vasaras_teksts():
    print("Spīd saule!")

poga1 = tk.Button(logs, text = 'Vasara',
                  command = vasaras_teksts
                  )

def teksta_lauks1():
    tekstaLoga1 = tk.Label(logs, text = 'Ziemā snieg!')
    tekstaLoga1.pack()

poga2= tk.Button(logs, text = 'Ziema',
                 command = teksta_lauks1)

exit_button = tk.Button(
    logs,
    text = "Exit",
    command = lambda: logs.quit()
)

poga1.pack()
poga2.pack()
exit_button.pack()

logs.mainloop()