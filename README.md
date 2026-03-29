# ⚡ SkillSnap — Student Skill & Mini-Project Tracker

A Flask web application with SQLite database connectivity that lets students track their technical skills, confidence levels, and associated mini-projects.

---

## 🚀 Features

- ✅ Add, View, Edit, Delete skills (full CRUD)
- ✅ Confidence rating (1–5 scale with visual dots/stars)
- ✅ Category breakdown dashboard with progress bars
- ✅ Stats: Total skills, average confidence, top category
- ✅ SQLite database — no external setup needed
- ✅ Clean, dark-themed responsive UI

---

## 🗂️ Project Structure

```
skillsnap/
├── app.py              ← Main Flask application (routes + DB logic)
├── skillsnap.db        ← SQLite database (auto-created on first run)
├── requirements.txt    ← Python dependencies
├── templates/
│   ├── base.html       ← Shared layout (nav, flash messages, CSS)
│   ├── index.html      ← Dashboard with stats and skill table
│   ├── add.html        ← Add new skill form
│   ├── edit.html       ← Edit existing skill form
│   └── view.html       ← Skill detail page
```

---

## 🛠️ Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/noushik-nani/skillsnap.git
cd skillsnap

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install Flask
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Open your browser at → **http://127.0.0.1:5000**

---

## 🗄️ Database Operations Demonstrated

| Operation | Where in Code |
|-----------|--------------|
| **CREATE table** | `init_db()` in `app.py` |
| **INSERT** | `add_skill()` route — `conn.execute('INSERT ...')` |
| **SELECT** | `index()` route — `conn.execute('SELECT * FROM skills ...')` |
| **UPDATE** | `edit_skill()` route — `conn.execute('UPDATE skills SET ...')` |
| **DELETE** | `delete_skill()` route — `conn.execute('DELETE FROM skills ...')` |

---

## 📝 Code Explanation

### `app.py`

```python
app = Flask(__name__)         # Create Flask app instance
app.secret_key = '...'        # Needed for flash messages (session)
DB = 'skillsnap.db'           # SQLite database file path
```

**`get_db()`** — Opens a connection to the SQLite database.
`conn.row_factory = sqlite3.Row` makes results accessible by column name (like a dict).

**`init_db()`** — Creates the `skills` table if it doesn't already exist. Called once when `app.py` starts.

**Table Schema:**
```sql
CREATE TABLE IF NOT EXISTS skills (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL,
    category  TEXT    NOT NULL,
    level     INTEGER NOT NULL CHECK(level BETWEEN 1 AND 5),
    project   TEXT,
    notes     TEXT,
    added_on  TEXT    NOT NULL
)
```

**Routes:**
- `GET /` — Fetches all skills, computes stats, renders dashboard
- `GET/POST /add` — Shows form; on POST, inserts new skill into DB
- `GET/POST /edit/<id>` — Shows pre-filled form; on POST, updates record
- `GET /delete/<id>` — Deletes the record and redirects
- `GET /view/<id>` — Fetches single skill and shows detail page

---

## 🌐 Push to GitHub

```bash
# Inside the skillsnap folder:
git init
git add .
git commit -m "Initial commit: SkillSnap Flask app"
git branch -M main
git remote add origin https://github.com/noushik-nani/skillsnap.git
git push -u origin main
```

> Make sure you create a repo named `skillsnap` on GitHub first at https://github.com/new

---

## 👨‍💻 Author

**Noushik Nani** — [noushiknani@gmail.com](mailto:noushiknani@gmail.com)
GitHub: [@noushik-nani](https://github.com/noushik-nani)
