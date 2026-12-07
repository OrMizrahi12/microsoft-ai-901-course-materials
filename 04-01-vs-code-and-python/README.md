# 04-01 Set up your desk for code: VS Code and Python

Rosa needs a tool she can run herself, not a playground tab that only one person can type into. From here on, every app the baggage desk builds runs from one folder on your own computer. In this lesson you install Visual Studio Code and Python, create the desk's project folder and its own virtual environment, and run your first Python program.

## What to remember
- **Visual Studio Code (VS Code):** a free editor for writing code, with your project files listed at its side.
- **Terminal:** the window where you type a line of text to tell your computer what to do and read what it answers.
- **Command:** one line typed in the terminal to make the computer do one thing.
- **Python:** a programming language that carries out the steps in a file from top to bottom.
- **Virtual environment:** a folder inside a project that keeps that project's add-ons apart from everything else on your computer.

## The steps
The numbers match the plates in the video. When a numbered plate appears, pause and do that step on your own machine.

1. **Open a terminal.**
   - **Linux (Ubuntu):** press `Ctrl+Alt+T`.
   - **Windows:** open Start, type `Terminal`, and open it.
   - **macOS:** open Spotlight (`Cmd+Space`), type `Terminal`, and press Return.

2. **Check whether Python is already installed.**
   - **Linux (Ubuntu):** run `python3 --version`. Ubuntu ships with Python 3.12 (for example `Python 3.12.3`).
   - **Windows:** go to `python.org` -> **Downloads**. Click **Download Python install manager** (the first button), run it, and say yes when it offers to install Python and to add it to PATH. Open a new terminal and run:
     ```powershell
     python --version
     ```
   - **macOS:** go to `python.org` -> **Downloads**, download the macOS installer, click through it, then run:
     ```bash
     python3 --version
     ```

3. **Open the Visual Studio Code download page.**
   In your browser, go to `code.visualstudio.com/download`.

4. **Download and install Visual Studio Code.**
   - **Linux (Ubuntu):** click the `.deb` download (`Debian, Ubuntu`). Once it lands in `Downloads`, run:
     ```bash
     sudo apt install ./Downloads/code_*.deb
     ```
     (Type `./Do` and press `Tab`, then `code` and press `Tab` so the terminal completes the file name.) Enter your password when prompted (nothing appears while you type it), answer `y` if `apt` asks to continue, and choose **Yes** when asked whether to add Microsoft's update repository.
   - **Windows:** run the **User Installer** and keep **Add to PATH** ticked.
   - **macOS:** open the `.dmg` file and drag **Visual Studio Code** into **Applications**.

5. **Open VS Code and check the text size.**
   - **Linux / Windows:** run `code` in your terminal.
   - **macOS:** open Visual Studio Code from Applications, open the Command Palette (`Cmd+Shift+P`), and run **Shell Command: Install 'code' command in PATH** so `code` works from Terminal.
   - Press `Ctrl+,` (`Cmd+,` on macOS) to open Settings, search for `font size`, and set **Editor: Font Size** to a size you read comfortably (21 in the video). Close Settings (`Ctrl+W` / `Cmd+W`) and close VS Code.

6. **Create the desk's project folder and move into it.** (Same on Linux, Windows, and macOS.)
   ```bash
   mkdir juniper-desk
   cd juniper-desk
   ```

7. **Create the project's virtual environment.**
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     ```
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     ```

8. **Linux only (when step 7 refuses with an `ensurepip` message):**
   Ubuntu ships Python without its environment maker. Install it, then repeat step 7:
   ```bash
   sudo apt install python3.12-venv
   python3 -m venv .venv
   ```
   (On Ubuntu `sudo apt install python3-venv` installs `python3.12-venv` too. Windows and macOS installers already include the environment maker, so skip this step there.)

9. **Turn the virtual environment on.**
   - **Linux / macOS:**
     ```bash
     source .venv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\activate
     ```
     If PowerShell refuses to run scripts, allow local scripts once, then run the activate line again:
     ```powershell
     Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
     .venv\Scripts\activate
     ```
   Your prompt now starts with `(.venv)`.

10. **Open the folder in VS Code.**
    ```bash
    code .
    ```
    The dot means "this folder". You should see `juniper-desk` with `.venv` inside the file list. On Windows, if `code` is not found, open a new terminal, move into `juniper-desk`, activate `.venv`, and try `code .` again.

11. **Write your first Python file.**
    Click **New File**, name it `desk_ready.py`, press `Ctrl+B` (`Cmd+B` on macOS) to hide the file list if you want more room, type these three lines, and save (`Ctrl+S` / `Cmd+S`):
    ```python
    print("Juniper Air baggage desk")
    print("Editor and Python: ready")
    print("Next: a question for desk-chat")
    ```

12. **Run the program.**
    Inside the active virtual environment, the command is `python` on every system:
    ```bash
    python desk_ready.py
    ```
    All three lines print in the order they sit in the file.

13. **Add a line in the middle and run again.**
    Add `print("Open reports: 312")` as line 2 of `desk_ready.py`, save, and run `python desk_ready.py` again (press the Up arrow and Enter). The new line prints second—Python reads the file from top to bottom, not in the order you typed the lines.

## Good to know
- **VS Code prompts:** when you open `juniper-desk` for the first time, VS Code may ask whether you trust the files in this folder (choose **Yes**) and may offer a Python add-on.
- **Built-in terminal:** VS Code also has a terminal of its own (**View** -> **Terminal**) that runs the same commands inside the editor window.

## Files
- `desk_ready.py`: the finished four-line file from step 13.

Juniper Air, its travelers, and every message in the course are made up for the course.
