import tkinter
from tkinter import ttk


root = tkinter.Tk()
frame = ttk.Frame(root, padding = 10)
frame.grid()
ttk.Label(frame, text="Clash of Clans tool").grid(column=0, row=0)


root.mainloop()