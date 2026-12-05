import random
import time
import sys
import os
import datetime
import winsound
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

def Error(message):
    messagebox.showerror("Vortex Error!", str(message))

def Confirm(question):
    return messagebox.askyesno("Vortex Confirm", str(question))

def Ask(question):
    return simpledialog.askstring("Vortex Question", str(question))

def AskNum(question):
    return simpledialog.askinteger("Vortex Number Question", str(question))

# --- Sound & System (New in V2!) ---
def Beep(freq=800, duration_ms=300):
    """Plays a beep sound at freq (Hz) for duration_ms milliseconds."""
    try:
        winsound.Beep(int(freq), int(duration_ms))
    except Exception:
        print("\a")

def PlaySound(wav_file):
    """Plays a .wav audio file on Windows."""
    if os.path.exists(wav_file):
        winsound.PlaySound(wav_file, winsound.SND_FILENAME | winsound.SND_ASYNC)
    else:
        Warn(f"Sound file not found: {wav_file}")

def Today():
    return datetime.date.today().strftime("%d %B %Y")

def Now():
    return datetime.datetime.now().strftime("%I:%M:%S %p")

# --- Text Helpers (New in V2!) ---
def Upper(text):
    return str(text).upper()

def Lower(text):
    return str(text).lower()

def Length(item):
    return len(item)

def Join(items_list, separator=" "):
    return str(separator).join(str(x) for x in items_list)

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

# --- Loops & Logic ---
def Repeat(times, action_func):
    for _ in range(times):
        action_func()

def Wait(seconds):
    time.sleep(seconds)

_last_if_matched = False

def happens_then(condition, requirement, code):
    global _last_if_matched
    caller_globals = sys._getframe(1).f_globals
    if condition == requirement:
        _last_if_matched = True
        exec(code, caller_globals)
    else:
        _last_if_matched = False

def elsecommand(itselse):
    global _last_if_matched
    if not _last_if_matched:
        caller_globals = sys._getframe(1).f_globals
        exec(itselse, caller_globals)

def forever(var_name, code):
    """Runs code while the variable named var_name is True."""
    caller_globals = sys._getframe(1).f_globals
    while caller_globals.get(var_name, False):
        exec(code, caller_globals)
        time.sleep(0.01)

# --- Files & Web ---
def SaveFile(filename, text):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(str(text))
    print(f"Saved to {filename}!")

def AppendFile(filename, text):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(str(text) + "\n")
    print(f"Added line to {filename}!")

def ReadFile(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        Warn(f"Could not find file: {filename}")
        return ""

def OpenWeb(url):
    clean_url = url.replace(",", ".")
    if not clean_url.startswith(("http://", "https://")):
        clean_url = "https://" + clean_url
    webbrowser.open(clean_url)


def func(letter, name, requirement, code):
    try:
        if len(name) == letter:
            caller_globals = sys._getframe(1).f_globals
            indented_code = textwrap.indent(code, "    ")
            exec(f"def {name}({requirement}):\n{indented_code}", caller_globals)
        else:
            Warn(f"Wrong number of letters! Expected {letter}, got {len(name)}.")
    except Exception as error:
        Error(f"Error creating function: {error}")

