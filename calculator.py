import tkinter as tk

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except:
        clear()
        entry.insert(0, "Error")

# Window
window = tk.Tk()
window.title("Calculator")
window.geometry("260x360")
window.configure(bg="black")
window.resizable(False, False)

# Entry
entry = tk.Entry(
    window,
    font=("Segoe UI", 18, "bold"),
    bg="#111111",
    fg="white",
    bd=10,
    relief=tk.FLAT,
    justify="right",
    insertbackground="white"
)
entry.pack(fill="x", padx=12, pady=12)

# Buttons frame
frame = tk.Frame(window, bg="black")
frame.pack()

buttons = [
    "C","/","*","-",
    "7","8","9","+",
    "4","5","6","=",
    "1","2","3","0",
    "."
]

row = col = 0

for btn in buttons:
    if btn == "C":
        cmd = clear
        color = "#c0392b"
    elif btn == "=":
        cmd = calculate
        color = "#1abc9c"
    elif btn in "+-*/":
        cmd = lambda b=btn: click(b)
        color = "#e67e22"
    else:
        cmd = lambda b=btn: click(b)
        color = "#2c2c2c"

    tk.Button(
        frame,
        text=btn,
        font=("Segoe UI", 14, "bold"),
        width=4,
        height=2,
        bg=color,
        fg="white",
        bd=0,
        activebackground="#555555",
        command=cmd
    ).grid(row=row, column=col, padx=4, pady=4)

    col += 1
    if col == 4:
        col = 0
        row += 1

window.mainloop()



