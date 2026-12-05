# Vortex IDE V2

**Vortex** is a lightweight, beginner-friendly programming language and multi-tab desktop IDE built from scratch by Harman.

Designed for both complete beginners and Python learners, Vortex uses clean, plain-English commands (`Say`, `Ask`, `Alert`, `Beep`, `Choose`) paired with its own signature syntax (`|...|` for function calls and `<...>` for strings) and custom `.vt` source files.

---

## What’s New in Version 2.0

* **Multi-Tab Code Editor:** Open, edit, and run multiple `.vt` files side by side with line numbers and keyboard shortcuts (`Ctrl+N`, `Ctrl+O`, `Ctrl+S`, `Ctrl+W`, `F5`).
* **Live Syntax Highlighting:** Built-in dark theme highlights Vortex commands, `<strings>`, numbers, and `#` comments automatically as you type.
* **Signature Vortex Syntax:** Call commands with `|...|` and write strings with `<...>` (e.g., `mylib.Say |<Hello World!>|`).
* **Bundled Single-File `.exe`:** `mylib.py` and `mylog.ico` are packaged inside `Vortex IDE.exe`—while still checking your `Desktop` and `Downloads` first so custom edits to `mylib.py` reload instantly!
* **New V2 Runtime Commands:** Includes `Beep`, `PlaySound`, `Confirm`, `Today`, `Now`, `Upper`, `Lower`, `Length`, and `AppendFile`.

---

## Quick Start & Installation

### Option 1: Standalone Windows App (Recommended)
1. Download **`Vortex IDE.exe`** from the [Releases](https://github.com/lalwaniharman10yr/vortex-ide/releases) page (or directly from the main repository folder).
2. Double-click **`Vortex IDE.exe`** to launch the IDE—`mylib.py` is already bundled inside!
3. *(Optional)* If you want to customize `mylib.py`, download **`mylib.py`** and place it on your **Desktop** or **Downloads** folder—Vortex IDE automatically loads your Desktop/Downloads version first.

### Option 2: Run from Python Source
1. Make sure **Python 3** is installed on your computer.
2. Download **`Vortex IDE.py`** and **`mylib.py`** into the same folder (or place `mylib.py` on your Desktop).
3. Run:
   ```bash
   python "Vortex IDE.py"
   ```

---

## Example Vortex V2 Code (`.vt`)

Every Vortex script must explicitly import `mylib` using **`Put |<mylib>|`** or **`Take_what |<mylib>, <Command>|`** before running commands:

```text
# Magic 8-Ball App in Vortex V2
Put |<mylib>|

name = mylib.Ask |<What is your name?>|
mylib.Alert |<Welcome to Vortex V2, >| + name

question = mylib.Ask |<Ask the Magic 8-Ball a yes/no question:>|
answer = mylib.Choose |[<Yes, definitely!>, <No way!>, <Ask again later...>, <100% yes!>]|

mylib.Beep |880, 200|
mylib.Alert |<Answer: >| + answer
mylib.Say |name, <asked:>, question, < -> >, answer|
```

---

## Built-In Command Reference (`mylib.py`)

| Category | Commands | Description |
| :--- | :--- | :--- |
| **Imports** | `Put \|<mylib>\|`, `Take_what \|<mylib>, <Fn>\|` | Required at the top of `.vt` files to load runtime commands |
| **Output & Popups** | `Say`, `Alert`, `Warn`, `Error`, `Confirm`, `Ask`, `AskNum` | Print to the shell or open GUI dialog boxes |
| **Sound & Time** | `Beep \|freq, ms\|`, `PlaySound \|<file.wav>\|`, `Today \|\|`, `Now \|\|`, `Wait \|sec\|` | Play Windows sounds, check date/time, or pause execution |
| **Text Helpers** | `Upper`, `Lower`, `Length`, `Join` | Transform and measure strings or lists |
| **Math & Random** | `Add`, `Sub`, `Subtract`, `Mul`, `Div`, `Power`, `Square`, `Pick`, `Choose` | Perform math calculations or pick random numbers/items |
| **Files & Web** | `SaveFile`, `AppendFile`, `ReadFile`, `OpenWeb` | Read/write local text files or launch URLs in your browser |

---

## Keyboard Shortcuts

* **`F5`** — Run the active `.vt` tab
* **`Ctrl + N`** — Open a new `.vt` tab
* **`Ctrl + O`** — Open one or more `.vt` files
* **`Ctrl + S`** — Save current `.vt` file
* **`Ctrl + W`** — Close current tab

---

## Project Structure

```text
vortex-ide/
├── index.html          # Interactive web playground & direct download page
├── Vortex IDE.py       # Vortex IDE V2 source code (multi-tab editor & transpiler)
├── mylib.py            # Core Vortex V2 runtime library
├── Vortex IDE.exe      # Standalone Windows executable
├── mylog.ico           # Custom Vortex application icon
└── README.md           # Project documentation
```

---

## Feedback & Ideas

Have an idea for a new command or feature in **Vortex V3**? Open an **Issue** in this repository or leave a comment on the [@Vortex-IDE YouTube channel](https://www.youtube.com/@Vortex-IDE)!
