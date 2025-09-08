#this file will talk to the database

import sqlite3

def add_task(title, due_date = None, is_complete = 0):
    #connect to the database or create it if it doesn't exits
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    #create table if it doesn't exist
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL UNIQUE,
                        due_date TEXT DEFAULT NULL,
                        is_complete BOOLEAN DEFAULT 0
                   )
    ''')
    cursor.execute('''
                   INSERT OR IGNORE INTO tasks (title, due_date, is_complete)
                   VALUES(?, ?, ?)
                   ''', (title, due_date, is_complete))
    conn.commit()
    conn.close()


def list_tasks():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute(
        '''SELECT * FROM tasks'''
    )
    rows = cursor.fetchall()
    #closing the connection
    conn.commit()
    conn.close()
    return rows

def show_table_schema():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('PRAGMA table_info(tasks);')
    columns = cursor.fetchall()
    for col in columns:
        print(col)
    conn.commit()
    conn.close()

def drop_tasks_table():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('DROP TABLE IF EXISTS tasks;')
    conn.commit()
    conn.close()

def remove_tasks(x):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tasks WHERE id = ?', (x,))
    conn.commit()
    conn.close()

def mark_complete(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    cursor.execute('SELECT is_complete FROM tasks WHERE id = ?', (task_id, ))
    if cursor.fetchone() is None:
        conn.close()
        return "Task ID is invalid"
    elif cursor.fetchone() == 1:
        conn.close()
        return "Task is already complete"
    else:
        cursor.execute('UPDATE tasks SET is_complete = 1 WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()
        return "Task is marked completed"



