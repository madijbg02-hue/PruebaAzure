import tkinter as tk
from tkinter import ttk

ops = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b,
}


def press(num):
    display.set(display.get() + str(num))


def clear():
    display.set('')


def calculate():
    try:
        expr = display.get()
        if expr == '':
            return
        result = eval(expr, {"__builtins__": {}}, ops)
        display.set(str(result))
    except Exception:
        display.set('Error')


try:
    root = tk.Tk()
    root.title('Calculadora')
    root.geometry('260x340')
    root.resizable(False, False)

    display = tk.StringVar()
    entry = ttk.Entry(root, textvariable=display, justify='right', font=('Segoe UI', 14))
    entry.grid(row=0, column=0, columnspan=4, sticky='ew', padx=10, pady=10)

    buttons = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
        ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
    ]

    for text, r, c in buttons:
        if text == 'C':
            cmd = clear
        else:
            cmd = lambda t=text: press(t)
        ttk.Button(root, text=text, command=cmd).grid(row=r, column=c, padx=4, pady=4, sticky='nsew')

    ttk.Button(root, text='=', command=calculate).grid(row=5, column=0, columnspan=4, padx=4, pady=4, sticky='ew')

    for i in range(4):
        root.columnconfigure(i, weight=1)
    for i in range(6):
        root.rowconfigure(i, weight=1)

    root.mainloop()
except tk.TclError:
    print('No se puede abrir la interfaz gráfica porque no hay un entorno visual disponible.')
    print('Ejecuta el script en tu equipo local o usa la versión de consola.')
