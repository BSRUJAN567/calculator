import tkinter as tk

# button click handler
def press(v):
    entry.insert(tk.END, v)
# enters the value of the button pressed into the calculator screen

# clear function
def clear():
    entry.delete(0, tk.END)
# clears the calculator screen deleting all characters

# calculate function
def calc():
    try:
        result = eval(entry.get())
        '''entry.get() retrieves the expression (e.g., "2+3*4") from the entry widget.'''

        entry.delete(0, tk.END)
        '''clears the entry widget to prepare for displaying the result.'''

        entry.insert(0, result)
        '''displays the calculated result '''

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "ERROR")
        # handles any errors during evaluation and displays "ERROR"

# main window creation
root = tk.Tk()
'''creates the main application window'''

root.title("Calculator")
# sets the title of the window to "Calculator"

root.config(bg="lightgray")
# sets the background color of the window to light gray

root.resizable(False, False)
# prevents the window from being resized

# entry widget (display screen)
entry = tk.Entry(
    root,
    font=("Arial", 24),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=10)
# creates an entry widget for displaying input and results

# button labels
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
]

# dynamic button creation
r = 1
c = 0
'''rows and columns counters for grid layout'''

for b in buttons:  # iterate through button labels
    cmd = calc if b == '=' else lambda x=b: press(x)
    '''if the button is '=', call calc()
    else call press() with the button value
    lambda x=b prevents late binding issue'''

    tk.Button(
        root,
        text=b,
        command=cmd, 
        width=5,
        height=2,
        bg="#ff9500" if b in "/*-+=" else "#3a3a3a",
        fg="white",
        bd=0,
    ).grid(row=r, column=c, padx=5, pady=5)

    c += 1
    # after 4 columns, move to next row
    if c == 4:
        c = 0
        r += 1
    # moves to next row after 4 buttons

# clear button
tk.Button(
    root,
    text='C',
    command=clear,  # ✅ FIXED (cmd → command)
    font=("Arial", 24),
    bg="#f3bf3b",
    fg="white",
    bd=0,
    width=23,
    height=2,
).grid(row=r, column=0, columnspan=4, padx=5, pady=5)
# creates a clear button that spans all columns

# event loop
root.mainloop()
'''keeps the application running and responsive to user input'''
