import tkinter as tk
from cProfile import label

root = tk.Tk()
root.title("Hello, this is a simple GUI program usimg Tkinter")
root.geometry("300x200")

def say_hello():
    label.config(text = "Button clicker")
label = tk.Label(root, text = "Hello, Tkinter!", font = ("Helvetica", 25))
label.pack()
button = tk.Button(root, text = "Click Me!", command = say_hello)
button.pack()
root.mainloop()
