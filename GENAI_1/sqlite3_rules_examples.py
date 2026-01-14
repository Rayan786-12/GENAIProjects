"""
Three Important Rules for Junior Developers Using SQLite3 (with Python Examples)
"""

import sqlite3
import time

# Rule 1: Always Use Parameterized Queries
def fetch_user_by_username(username):
    with sqlite3.connect("example.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cursor.fetchall()

# Rule 2: Properly Manage Database Connections
def get_all_users():
    with sqlite3.connect("example.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()

# Rule 3: Be Mindful of Write Concurrency
def safe_write(query, params):
    max_retries = 5
    retry_delay = 0.2  # 200ms
    for attempt in range(max_retries):
        try:
            with sqlite3.connect("example.db") as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                conn.commit()
            return True
        except sqlite3.OperationalError as e:
            if "database is locked" in str(e):
                time.sleep(retry_delay)
            else:
                raise
    raise Exception("Could not write to database after several retries.")

# Example usage:
if __name__ == "__main__":
    print("Fetching a user by username:")
    print(fetch_user_by_username("newuser"))

    print("Fetching all users:")
    print(get_all_users())

    print("Safely writing a new user:")
    safe_write("INSERT INTO users (username) VALUES (?)", ("anotheruser",))

