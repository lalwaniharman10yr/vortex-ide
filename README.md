# Vortex IDE

**Vortex** is a lightweight, beginner-friendly programming language and desktop IDE built from scratch. 

I started building Vortex around age 10 because I wanted to understand how programming languages work under the hood—from reading text commands to running real programs on a computer. It is still a work in progress, and I'm sharing it here in case anyone else wants to try it out or explore how a simple interpreter is put together.

---

## Features

* **Custom Language Shell:** Write and run Vortex code directly inside the desktop IDE.
* **Lightweight Runtime:** Powered by a single core library file (`mylib.py`).
* **Standalone Windows App:** Packaged as `Vortex IDE.exe` for easy setup on Windows.

---

## Quick Start & Installation

To run Vortex on your computer, you need **both** the IDE executable and the core library file:

1. Download **`Vortex IDE.exe`** from the `dist/` folder (or from the [website](https://lalwaniharman10yr.github.io/vortex-ide/)).
2. Download **`mylib.py`** from the main repository folder.
3. **Important:** Place both `Vortex IDE.exe` and `mylib.py` inside the **same folder** on your computer.
4. Double-click **`Vortex IDE.exe`** to launch the shell and start coding!

---

## Example Code

Here is a quick look at what Vortex syntax looks like:

```text
# Replace this with a real Vortex snippet!
print "Hello, World!"
```

---

## Project Structure

```text
vortex-ide/
├── index.html          # Interactive web demo & download page
├── mylib.py            # Core Vortex language runtime library (Required)
├── README.md           # Project documentation
└── dist/
    └── Vortex IDE.exe  # Standalone Windows executable
```

---

## Feedback & Ideas

Since I am still learning and improving Vortex, feedback, bug reports, and ideas for new language features are always welcome! Feel free to open an **Issue** in this repository if you try it out.
