import tkinter as tk
from tkinter import messagebox
import math

# Main window
root = tk.Tk()
root.title("SmartCalc Pro")
root.geometry("400x600")
root.config(bg="#1e1e1e")

# Expression variable
expression = ""

# History list
history = []

# Entry field
entry = tk.Entry(
    root,
    font=("Arial", 24),
    bd=10,
    relief=tk.FLAT,
    bg="#2d2d2d",
    fg="white",
    insertbackground="white",
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=25, padx=10, pady=10)

# Functions
def press(value):
    global expression
    expression += str(value)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

def calculate():
    global expression

    try:
        result = str(eval(expression))
        history.append(expression + " = " + result)

        entry.delete(0, tk.END)
        entry.insert(tk.END, result)

        expression = result

    except:
        messagebox.showerror("Error", "Invalid Expression")
        clear()

def scientific(func):
    global expression

    try:
        value = eval(expression)

        if func == "sqrt":
            result = math.sqrt(value)

        elif func == "sin":
            result = math.sin(math.radians(value))

        elif func == "cos":
            result = math.cos(math.radians(value))

        elif func == "tan":
            result = math.tan(math.radians(value))

        elif func == "log":
            result = math.log10(value)

        history.append(f"{func}({value}) = {result}")

        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))

        expression = str(result)

    except:
        messagebox.showerror("Error", "Invalid Calculation")
        clear()

def show_history():
    history_window = tk.Toplevel(root)
    history_window.title("Calculation History")
    history_window.geometry("350x400")

    text = tk.Text(history_window, font=("Arial", 12))
    text.pack(fill="both", expand=True)

    for item in history:
        text.insert(tk.END, item + "\n")

def export_history():
    with open("history.txt", "w") as file:
        for item in history:
            file.write(item + "\n")

    messagebox.showinfo("Exported", "History saved as history.txt")

# Button Frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack()

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

# Create buttons
for row in buttons:
    row_frame = tk.Frame(frame, bg="#1e1e1e")
    row_frame.pack(expand=True, fill="both")

    for button in row:
        btn = tk.Button(
            row_frame,
            text=button,
            font=("Arial", 18),
            bg="#333333",
            fg="white",
            relief=tk.FLAT,
            height=2,
            width=5
        )

        btn.pack(side="left", expand=True, fill="both", padx=5, pady=5)

        if button == "=":
            btn.config(command=calculate)
        else:
            btn.config(command=lambda b=button: press(b))

# Scientific Buttons
science_frame = tk.Frame(root, bg="#1e1e1e")
science_frame.pack(fill="both")

science_buttons = [
    ("√", "sqrt"),
    ("sin", "sin"),
    ("cos", "cos"),
    ("tan", "tan"),
    ("log", "log")
]

for text, func in science_buttons:
    btn = tk.Button(
        science_frame,
        text=text,
        font=("Arial", 14),
        bg="#444444",
        fg="white",
        relief=tk.FLAT,
        command=lambda f=func: scientific(f)
    )

    btn.pack(side="left", expand=True, fill="both", padx=5, pady=5)

# Bottom Buttons
bottom_frame = tk.Frame(root, bg="#1e1e1e")
bottom_frame.pack(fill="both")

tk.Button(
    bottom_frame,
    text="Clear",
    font=("Arial", 14),
    bg="red",
    fg="white",
    command=clear
).pack(side="left", expand=True, fill="both", padx=5, pady=5)

tk.Button(
    bottom_frame,
    text="History",
    font=("Arial", 14),
    bg="blue",
    fg="white",
    command=show_history
).pack(side="left", expand=True, fill="both", padx=5, pady=5)

tk.Button(
    bottom_frame,
    text="Export",
    font=("Arial", 14),
    bg="green",
    fg="white",
    command=export_history
).pack(side="left", expand=True, fill="both", padx=5, pady=5)

# Run app
root.mainloop()