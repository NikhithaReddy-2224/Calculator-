import tkinter as tk
import math

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(str(screen.get()))
            screen_var.set(result)
        except Exception:
            screen_var.set("Error")
    elif text == "C":
        screen_var.set("")
    elif text == "√":
        try:
            value = float(screen.get())
            screen_var.set(math.sqrt(value))
        except Exception:
            screen_var.set("Error")
    elif text == "^":
        screen_var.set(screen_var.get() + "**")  # Python uses ** for power
    elif text == "%":
        try:
            value = float(screen.get())
            screen_var.set(value / 100)
        except Exception:
            screen_var.set("Error")
    else:
        screen_var.set(screen_var.get() + text)

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("320x450")

# Entry screen
screen_var = tk.StringVar()
screen = tk.Entry(root, textvar=screen_var, font="Arial 20", justify="right")
screen.pack(fill="both", ipadx=8, padx=10, pady=10)

# Button layout
buttons = [
    ["7", "8", "9", "+"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "*"],
    ["C", "0", "=", "/"],
    ["√", "^", "%"]
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn_text in row:
        b = tk.Button(frame, text=btn_text, font="Arial 15", height=2, width=6)
        b.pack(side="left", expand=True, fill="both")
        b.bind("<Button-1>", click)

root.mainloop()
