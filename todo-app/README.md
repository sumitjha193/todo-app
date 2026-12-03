# My To-Do List App (Python + Flask)

A simple web app to add, complete and delete tasks.
Built to learn **Python**, **Git** and **GitHub** step by step on **Windows**.

---

## Part 1: Install the tools (one time only)

### 1. Install Python
1. Go to https://www.python.org/downloads/ and download the latest Python for Windows.
2. Run the installer. **Tick "Add python.exe to PATH"** at the bottom of the first screen. This is important.
3. Click **Install Now**.
4. Check it worked: open **Command Prompt** (press Start, type `cmd`) and run:
   ```
   python --version
   ```
   You should see something like `Python 3.x.x`.

### 2. Install Git
1. Go to https://git-scm.com/download/win and download Git for Windows.
2. Run the installer and keep the default options.
3. Check it worked:
   ```
   git --version
   ```
4. Tell Git who you are (use the same email you'll use for GitHub):
   ```
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```

### 3. Install VS Code (code editor)
1. Download from https://code.visualstudio.com/ and install.
2. Open VS Code, go to **Extensions** (left sidebar) and install **Python** (by Microsoft).

### 4. Create a GitHub account
Sign up at https://github.com. It's free.

---

## Part 2: Run the app on your computer

1. Create a folder, for example `C:\Projects\todo-app`, and put these files in it:
   ```
   todo-app\
     app.py
     requirements.txt
     .gitignore
     README.md
     templates\
       index.html
   ```
   Note: `index.html` must be inside a folder named `templates`.

2. Open the folder in VS Code: **File > Open Folder**.

3. Open the terminal in VS Code: **Terminal > New Terminal**.

4. Create a **virtual environment** (a private space for this project's Python packages):
   ```
   python -m venv venv
   ```

5. Turn it on:
   ```
   venv\Scripts\activate
   ```
   You'll see `(venv)` at the start of the line.
   If you get an error about scripts being disabled, run this once, then try again:
   ```
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```

6. Install Flask:
   ```
   pip install -r requirements.txt
   ```

7. Run the app:
   ```
   python app.py
   ```

8. Open your browser at **http://127.0.0.1:5000**. Your To-Do app is running!
   To stop it, press `Ctrl + C` in the terminal.

---

## Part 3: Save your work with Git

Git keeps a history of your code, like save points in a game.

In the VS Code terminal (inside your project folder):

```
git init                      # start tracking this folder with Git
git add .                     # select all files to save
git commit -m "First version of To-Do app"   # save a snapshot
```

Every time you make a change you're happy with, repeat:
```
git add .
git commit -m "Describe what you changed"
```

Useful commands:
| Command | What it does |
|---|---|
| `git status` | Shows which files changed |
| `git log --oneline` | Shows your history of saves |
| `git diff` | Shows exactly what changed |

---

## Part 4: Put your code on GitHub

1. On GitHub, click **+ > New repository**.
2. Name it `todo-app`, leave it **empty** (don't add a README), and click **Create repository**.
3. GitHub shows some commands. Run these in your terminal (replace `YOUR-USERNAME`):
   ```
   git remote add origin https://github.com/YOUR-USERNAME/todo-app.git
   git branch -M main
   git push -u origin main
   ```
4. A browser window asks you to sign in to GitHub the first time. Approve it.
5. Refresh your GitHub page. Your code is online!

After this, to upload new changes:
```
git add .
git commit -m "What you changed"
git push
```

---

## How the app works

| File | What it does |
|---|---|
| `app.py` | The Python code. Each `@app.route` is a page or action (show, add, done, delete). |
| `templates/index.html` | The web page you see. `{{ }}` and `{% %}` let Python insert the tasks. |
| `todo.db` | The database file. Created automatically the first time you run the app. |
| `requirements.txt` | List of Python packages the app needs. |
| `.gitignore` | Files Git should not upload (your virtual environment and local database). |

---

## Practice ideas (try these next)

1. Change the page title and colours in `index.html`.
2. Add a **due date** to each task.
3. Add a **priority** (High / Medium / Low).
4. Show a count like "3 of 5 tasks done".
5. Add an **Edit** button to rename a task.

Commit and push after each one. That's how you build the Git habit.
