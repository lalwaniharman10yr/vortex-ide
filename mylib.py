import random
import time
from tkinter import messagebox, simpledialog
import webbrowser
import textwrap

# --- Output & Input ---
def Say(*words):
  print(*words)


def Alert(message):
  messagebox.showinfo("My Language", str(message))


def Warn(message):
  messagebox.showwarning("Warning!", str(message))


def Ask(question):
  return simpledialog.askstring("Question", question)


def AskNum(question):
  return simpledialog.askinteger("Number Question", question)


# --- Math & Random ---
def Add(*numbers):
  return sum(numbers)


def Sub(a, b):
  return a - b


def Mul(a, b):
  return a * b


def Div(a, b):
  return a / b


def Pick(low, high):
  return random.randint(low, high)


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
  webbrowser.open(url)
  
def happens_then(condition, requirement, code):

    indented_code = textwrap.indent("    ", code)

    cod = f"if {condition} == {requirement!r}:\n{indented_code}"
    exec(cod, globals())

def forever(value, code) :
    while value :
        exec(code, globals())
