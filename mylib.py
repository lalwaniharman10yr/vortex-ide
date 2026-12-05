import random
import time
import sys
from tkinter import messagebox, simpledialog
import webbrowser
import textwrap

# --- Output & Input ---
def Say(*words):
    print(*words)

def Alert(message):
    messagebox.showinfo("Vortex", str(message))

def Warn(message):
    messagebox.showwarning("Vortex Warning!", str(message))

def Ask(question):
    return simpledialog.askstring("Vortex Question", question)

def AskNum(question):
    return simpledialog.askinteger("Vortex Number Question", question)

# --- Math & Random ---
def Add(*numbers):
    return sum(numbers)

def Sub(a, b):
    return a - b

def Subtract(a, b):
    return a - b

def Mul(a, b):
    return a * b

def Div(a, b):
    if b == 0:
        Warn("Cannot divide by zero!")
        return 0
    return a / b

def Power(a, b):
    return a ** b

def Square(a):
    return a * a

def Pick(low, high):
    return random.randint(low, high)

def int_choose(high):
    return random.randint(1, high)

def Choose(items_list):
    return random.choice(items_list)

# --- Loops & Time ---
def Repeat(times, action_func):
    for _ in range(times):
        action_func()

def Wait(seconds):
    time.sleep(seconds)

# --- Files & Web ---
def SaveFile(filename, text):
    with open(filename, "w") as f:
        f.write(str(text))
    print(f"Saved to {filename}!")

def ReadFile(filename):
    with open(filename, "r") as f:
        return f.read()

def OpenWeb(url):
    clean_url = url.replace(",", ".")
    if not clean_url.startswith(("http://", "https://")):
        clean_url = "https://" + clean_url
    webbrowser.open(clean_url)

def happens_then(condition, requirement, code):
    caller_globals = sys._getframe(1).f_globals
    indented_code = textwrap.indent(code, "    ")
    cod = f"if {condition} == {requirement!r}:\n{indented_code}"
    exec(cod, caller_globals)

def forever(value, code):
    caller_globals = sys._getframe(1).f_globals
    while value:
        exec(code, caller_globals)
