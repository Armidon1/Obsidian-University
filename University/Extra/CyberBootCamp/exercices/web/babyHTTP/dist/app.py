from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, UserMixin, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import shortuuid
import os
import subprocess
import re

DEFAULT_PROPIC = 'https://github.com/TheRomanXpl0it/TheRomanXpl0it.github.io/blob/master/assets/img/logo_ascii.png?raw=true'
BANNED_WORDS = ['ALL', 'RIGHT', 'REFERENCES', 'COMMIT', 'EXIT', 'YEAR', 'REVOKE', 'UPDATE', 'TRUNCATE', 'OR', 'SELECT', 'WHEN', 'FUNCTION', 'RENAME', 'NULL', 'CONSTRAINT', 'EXISTS', 'END', 'WHERE', 'CONVERT', 'CAST', 'USING', 'DISTINCT', 'INSERT', 'BEGIN', 'DATABASE', 'VIEW', 'SOME', 'LIMIT', 'DECLARE', 'ADD', 'CHECK', 'UNLOCK', 'SECOND', 'GRANT', 'CLOSE', 'GROUP', 'INNER', 'AND', 'LOCK', 'EXPLAIN', 'PROCEDURE', 'ORDER', 'EXTRACT', 'LIKE', 'UNIQUE', 'FOREIGN', 'HAVING', 'CURSOR', 'LOOP', 'HOUR', 'ANY', 'GOTO', 'DROP', 'TRIGGER', 'INDEX', 'OFFSET', 'FROM', 'MINUTE', 'OPEN', 'VALUES', 'DATE', 'TABLESPACE', 'PRIMARY', 'TABLE', 'COLUMN', 'BETWEEN', 'ANALYZE', 'FETCH', 'FORMAT', 'TYPE', 'CREATE', 'OUTER', 'CROSS', 'UNION', 'TIME', 'FULL', 'SAVEPOINT', 'DAY', 'DELETE', 'DEFAULT', 'CASE', 'ROLLBACK', 'THEN', 'WHILE', 'TIMESTAMP', 'ALTER', 'NATURAL', 'JOIN', 'AUTO_INCREMENT', 'INTO', 'MONTH', 'ELSE', 'NOT', 'LEFT']

subprocess.run(["python3", "setup.py"])


app = Flask(__name__, static_folder="static", template_folder="templates")

# session setup
app.secret_key = os.urandom(64)

login_manager = LoginManager()
login_manager.init_app(app)

class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password

@login_manager.user_loader
def load_user(user_id):

    user = get_user(user_id)

    if user:
        return User(user['id'], user['username'], user['password'])
    else:
        return None


# function declarations

def get_db_connection():
    conn = sqlite3.connect("Bonu_scultura.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_all(table):
    conn = get_db_connection()
    res = conn.execute("SELECT * FROM %s" % table).fetchall()
    conn.close()
    return res

def get_article(article_id):
    conn = get_db_connection()
    article = conn.execute("SELECT * FROM articles WHERE id = ?", (article_id,)).fetchone()
    conn.close()
    return article

def get_user(user_id):
    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    return user

def get_user_by_username(username):
    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    conn.close()
    return user

def search_article_query(search):
    for i in BANNED_WORDS:
        search = re.sub(i, '', search, flags=re.IGNORECASE)
    conn = get_db_connection()
    print(search)
    articles = conn.execute("SELECT * FROM articles WHERE name LIKE \"%s\"""" % ("%" + search + "%")).fetchall()
    conn.close()
    return articles

def search_user_query(search):
    for i in BANNED_WORDS:
        search = re.sub(i, '', search, flags=re.IGNORECASE)
    conn = get_db_connection()
    print(search)
    users = conn.execute("""SELECT * FROM users WHERE username LIKE \"%s\"""" % ("%" + search + "%")).fetchall()
    conn.close()
    return users

def register_query(username, password, propic):
    conn = get_db_connection()
    try:
        conn.execute("INSERT INTO users VALUES (?, ?, ?, 0, ?)", (shortuuid.uuid(), username, password, propic))
        conn.commit()
        return redirect(url_for('login'))
    except sqlite3.IntegrityError:
        return render_template('error.html', error='Username already taken', generator_URL=url_for('register'))
    except:
        return render_template('error.html', error='Server bee bee boop. Try again or contact an admin', generator_URL=url_for('register'))
    finally:
        conn.close()

def propic_update(propic):
    conn = get_db_connection()
    try:
        conn.execute("UPDATE users SET propic = ? WHERE id = ?", (propic, current_user.id))
        conn.commit()
    except:
        return render_template('error.html', error='Server bee bee boop. Try again or contact an admin', generator_URL=url_for('edit_account'))
    finally:
        conn.close()
    



# ROUTES


# articles related

@app.route('/')
def index():
    articles = get_all("articles")
    return render_template('index.html', articles=articles)


@app.route('/article/<article_id>')
def article(article_id):
    article = get_article(article_id)
    return render_template('article.html', article=article)


@app.post('/search_article')
def search_article():
    search = request.form['search']

    articles = search_article_query(search)
    return render_template('index.html', articles=articles)


# account related

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        propic = request.form['propic'] or DEFAULT_PROPIC

        if not username or not password:
            return render_template('error.html', error='Username and password are required', generator_URL=url_for('register'))

        return register_query(username, password, propic)
    else:
        return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():

    if current_user.is_authenticated:
        return redirect(url_for('account'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = get_user_by_username(username)

        # log the user in if the password is correct
        if user and check_password_hash(user['password'], password):
            user_obj = User(user['id'], user['username'], user['password'])
            login_user(user_obj)
            return redirect(url_for('index'))
        else:
            return render_template('error.html', error='Invalid username or password', generator_URL=url_for('login'))
        
    else:
        return render_template('login.html')


@app.post('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/account')
def account():
    if not current_user.is_authenticated:
        return redirect(url_for('login'))
    
    user = get_user(current_user.id)

    return render_template('account.html', user=user)


@app.route('/account/<user_id>')
def account_other(user_id):
    if not current_user.is_authenticated:
        return redirect(url_for('login'))
    
    user = get_user(user_id)

    return render_template('other_account.html', user=user)


@app.route('/account/edit', methods=['GET', 'POST'])
def edit_account():
    if not current_user.is_authenticated:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        propic = request.form['propic']
        
        propic_update(propic)

        return redirect(url_for('account'))
    
    else:
        user = get_user(current_user.id)
        return render_template('edit_account.html', user=user)



# users related

@app.route('/users')
def users():
    if not current_user.is_authenticated:
        return redirect(url_for('login'))
    
    users = get_all("users")

    return render_template('users.html', users=users)


@app.post('/search_user')
def search_user():
    search = request.form['search']

    users = search_user_query(search)
    return render_template('users.html', users=users)



if __name__ == '__main__':
    app.run(debug=True, port=1337, host="0.0.0.0")
