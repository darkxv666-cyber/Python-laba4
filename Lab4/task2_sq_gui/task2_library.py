import sqlite3
import hashlib
import json
import tkinter as tk
from tkinter import messagebox, filedialog

# ---------- DATABASE ----------

def connect_db():
    return sqlite3.connect("library.db")

def create_tables():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        login TEXT UNIQUE,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS authors(
        id INTEGER PRIMARY KEY,
        name TEXT,
        country TEXT,
        born INTEGER,
        died INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY,
        author_id INTEGER,
        title TEXT,
        pages INTEGER,
        publisher TEXT,
        year INTEGER
    )
    """)

    conn.commit()
    conn.close()

# ---------- HASH PASSWORD ----------

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()

# ---------- LOGIN ----------

def login():
    login = login_entry.get()
    password = hash_password(password_entry.get())

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE login=? AND password=?", (login,password))
    user = cur.fetchone()

    conn.close()

    if user:
        messagebox.showinfo("OK", "Login successful")
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Error", "Invalid login")

# ---------- MAIN WINDOW ----------

def open_main_window():
    global authors_list

    window = tk.Tk()
    window.title("Library")

    tk.Label(window,text="Authors").pack()

    authors_list = tk.Listbox(window,width=50)
    authors_list.pack()

    tk.Button(window,text="Load Authors",command=load_authors).pack()
    tk.Button(window,text="Add Author",command=add_author_window).pack()
    tk.Button(window,text="Export Author",command=export_author).pack()

    window.mainloop()

# ---------- LOAD AUTHORS ----------

def load_authors():
    authors_list.delete(0,tk.END)

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM authors")

    for a in cur.fetchall():
        authors_list.insert(tk.END,f"{a[0]} | {a[1]} | {a[2]} | {a[3]}-{a[4]}")

    conn.close()

# ---------- ADD AUTHOR ----------

def add_author_window():

    win = tk.Toplevel()

    tk.Label(win,text="Name").pack()
    name=tk.Entry(win)
    name.pack()

    tk.Label(win,text="Country").pack()
    country=tk.Entry(win)
    country.pack()

    tk.Label(win,text="Born").pack()
    born=tk.Entry(win)
    born.pack()

    tk.Label(win,text="Died").pack()
    died=tk.Entry(win)
    died.pack()

    def save():

        conn=connect_db()
        cur=conn.cursor()

        cur.execute("""
        INSERT INTO authors(name,country,born,died)
        VALUES(?,?,?,?)
        """,(name.get(),country.get(),born.get(),died.get()))

        conn.commit()
        conn.close()

        win.destroy()
        load_authors()

    tk.Button(win,text="Save",command=save).pack()

# ---------- EXPORT AUTHOR ----------

def export_author():

    selection = authors_list.curselection()

    if not selection:
        return

    text = authors_list.get(selection[0])
    parts = text.split("|")

    author = {
        "name":parts[1].strip(),
        "country":parts[2].strip(),
        "years":[parts[3].split("-")[0],parts[3].split("-")[1]]
    }

    file = filedialog.asksaveasfilename()

    if file.endswith(".json"):
        with open(file,"w") as f:
            json.dump(author,f,indent=4)

    else:
        xml=f"""
<author>
<name>{author['name']}</name>
<country>{author['country']}</country>
<years born="{author['years'][0]}" died="{author['years'][1]}"/>
</author>
"""

        with open(file,"w") as f:
            f.write(xml)

# ---------- START PROGRAM ----------

create_tables()

conn = connect_db()
cur = conn.cursor()

# создаём тестового пользователя
cur.execute("SELECT * FROM users WHERE login='admin'")
if not cur.fetchone():
    cur.execute("INSERT INTO users(login,password) VALUES(?,?)",
                ("admin",hash_password("admin")))

conn.commit()
conn.close()

# ---------- LOGIN WINDOW ----------

login_window = tk.Tk()
login_window.title("Login")

tk.Label(login_window,text="Login").pack()
login_entry=tk.Entry(login_window)
login_entry.pack()

tk.Label(login_window,text="Password").pack()
password_entry=tk.Entry(login_window,show="*")
password_entry.pack()

tk.Button(login_window,text="Login",command=login).pack()

login_window.mainloop()