from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'skillsnap_secret_key'
DB = 'skillsnap.db'

# ── DB INIT ────────────────────────────────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                name      TEXT    NOT NULL,
                category  TEXT    NOT NULL,
                level     INTEGER NOT NULL CHECK(level BETWEEN 1 AND 5),
                project   TEXT,
                notes     TEXT,
                added_on  TEXT    NOT NULL
            )
        ''')
        conn.commit()

# ── ROUTES ─────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    db = get_db()
    skills   = db.execute('SELECT * FROM skills ORDER BY added_on DESC').fetchall()
    total    = len(skills)
    avg_lvl  = round(sum(s['level'] for s in skills) / total, 1) if total else 0
    cats     = {}
    for s in skills:
        cats[s['category']] = cats.get(s['category'], 0) + 1
    top_cat  = max(cats, key=cats.get) if cats else '—'
    return render_template('index.html', skills=skills,
                           total=total, avg_lvl=avg_lvl,
                           top_cat=top_cat, cats=cats)


@app.route('/add', methods=['GET', 'POST'])
def add_skill():
    if request.method == 'POST':
        name     = request.form['name'].strip()
        category = request.form['category'].strip()
        level    = int(request.form['level'])
        project  = request.form['project'].strip()
        notes    = request.form['notes'].strip()
        if not name or not category:
            flash('Skill name and category are required!', 'error')
            return redirect(url_for('add_skill'))
        with get_db() as conn:
            conn.execute(
                'INSERT INTO skills (name, category, level, project, notes, added_on) VALUES (?,?,?,?,?,?)',
                (name, category, level, project, notes, datetime.now().strftime('%Y-%m-%d %H:%M'))
            )
            conn.commit()
        flash(f'✅ "{name}" added to your SkillSnap!', 'success')
        return redirect(url_for('index'))
    return render_template('add.html')


@app.route('/edit/<int:skill_id>', methods=['GET', 'POST'])
def edit_skill(skill_id):
    db    = get_db()
    skill = db.execute('SELECT * FROM skills WHERE id=?', (skill_id,)).fetchone()
    if not skill:
        flash('Skill not found.', 'error')
        return redirect(url_for('index'))
    if request.method == 'POST':
        name     = request.form['name'].strip()
        category = request.form['category'].strip()
        level    = int(request.form['level'])
        project  = request.form['project'].strip()
        notes    = request.form['notes'].strip()
        with get_db() as conn:
            conn.execute(
                'UPDATE skills SET name=?, category=?, level=?, project=?, notes=? WHERE id=?',
                (name, category, level, project, notes, skill_id)
            )
            conn.commit()
        flash(f'✏️ "{name}" updated!', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', skill=skill)


@app.route('/delete/<int:skill_id>')
def delete_skill(skill_id):
    with get_db() as conn:
        skill = conn.execute('SELECT name FROM skills WHERE id=?', (skill_id,)).fetchone()
        conn.execute('DELETE FROM skills WHERE id=?', (skill_id,))
        conn.commit()
    if skill:
        flash(f'🗑️ "{skill["name"]}" removed.', 'info')
    return redirect(url_for('index'))


@app.route('/view/<int:skill_id>')
def view_skill(skill_id):
    skill = get_db().execute('SELECT * FROM skills WHERE id=?', (skill_id,)).fetchone()
    if not skill:
        flash('Skill not found.', 'error')
        return redirect(url_for('index'))
    return render_template('view.html', skill=skill)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
