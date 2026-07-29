import sqlite3
from datetime import datetime


def create_db():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # Users Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # Prediction History Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        car_name TEXT,
        predicted_price REAL,
        date_time TEXT
    )
    """)

    conn.commit()
    conn.close()


def register_user(username, password):

    if username.strip() == "" or password.strip() == "":
        return False

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    try:

        cur.execute(
            "INSERT INTO users(username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(username, password):

    if username.strip() == "" or password.strip() == "":
        return None

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cur.fetchone()

    conn.close()

    return user


def save_prediction(username, car_name, predicted_price):

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO history
        (username, car_name, predicted_price, date_time)
        VALUES (?, ?, ?, ?)
        """,
        (
            username,
            car_name,
            predicted_price,
            datetime.now().strftime("%d-%m-%Y %H:%M")
        )
    )

    conn.commit()
    conn.close()


def get_history(username):

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        """
        SELECT car_name, predicted_price, date_time
        FROM history
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    data = cur.fetchall()

    conn.close()

    return data


create_db()