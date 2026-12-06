import sqlite3, bcrypt
DB = "futuresecure.db"
def get_db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c
def init_db():
    c = get_db()
    c.execute("""CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT UNIQUE, password TEXT, branch TEXT, year INTEGER)""")
    c.execute("""CREATE TABLE IF NOT EXISTS study(id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, subject TEXT, hours REAL, date TEXT)""")
    c.commit(); c.close()
def register(name,email,pw,branch,year):
    try:
        h = bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()
        c=get_db(); c.execute("INSERT INTO users(name,email,password,branch,year) VALUES(?,?,?,?,?)",(name,email,h,branch,year)); c.commit(); c.close()
        return True
    except: return False
def login(email,pw):
    c=get_db(); u=c.execute("SELECT * FROM users WHERE email=?",(email,)).fetchone(); c.close()
    if u and bcrypt.checkpw(pw.encode(), u["password"].encode()):
        return dict(u)
    return None
def save_study(email, subject, hours, date):
    c=get_db(); c.execute("INSERT INTO study(email,subject,hours,date) VALUES(?,?,?,?)",(email,subject,hours,date)); c.commit(); c.close()
def get_study(email):
    c=get_db(); rows=c.execute("SELECT * FROM study WHERE email=?",(email,)).fetchall(); c.close()
    return [dict(r) for r in rows]