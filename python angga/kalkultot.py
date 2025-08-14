import tkinter as tk

# Functions for calculator operations
def btn_click(item):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, str(current) + str(item))

def btn_clear():
    display.delete(0, tk.END)

def btn_equal():
    try:
        equation = display.get()
        result = eval(equation)
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Creating the GUI
root = tk.Tk()
root.title("Simple Calculator")

# Display
display = tk.Entry(root, width=35, borderwidth=5)
display.grid(row=0, column=0, columnspan=4)

# Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

row_num = 1
col_num = 0

for button in buttons:
    if button == 'C':
        tk.Button(root, text=button, padx=40, pady=20, command=btn_clear).grid(row=row_num, column=col_num)
    elif button == '=':
        tk.Button(root, text=button, padx=40, pady=20, command=btn_equal).grid(row=row_num, column=col_num)
    else:
        tk.Button(root, text=button, padx=40, pady=20, command=lambda item=button: btn_click(item)).grid(row=row_num, column=col_num)

    col_num += 1
    if col_num > 3:
        col_num = 0
        row_num += 1

root.mainloop()
