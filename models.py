from lib import db
import sqlite3

def add_book(title, author='Unknown', copies=1):
    conn = db.get_conn()
    cur = conn.cursor()
    cur.execute('INSERT INTO books (title, author, total_copies, available_copies) VALUES (?, ?, ?, ?)',
                (title, author, copies, copies))
    conn.commit()
    book_id = cur.lastrowid
    conn.close()
    return book_id

def list_books():
    conn = db.get_conn()
    cur = conn.cursor()
    cur.execute('SELECT id, title, author, total_copies, available_copies FROM books ORDER BY id')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def register_user(name):
    conn = db.get_conn()
    cur = conn.cursor()
    cur.execute('INSERT INTO users (name) VALUES (?)', (name,))
    conn.commit()
    uid = cur.lastrowid
    conn.close()
    return uid

def list_users():
    conn = db.get_conn()
    cur = conn.cursor()
    cur.execute('SELECT id, name FROM users ORDER BY id')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def borrow_book(user_id, book_id):
    conn = db.get_conn()
    cur = conn.cursor()
    # check user
    cur.execute('SELECT id FROM users WHERE id=?', (user_id,))
    if cur.fetchone() is None:
        conn.close()
        return False, 'User not found'
    # check book
    cur.execute('SELECT id, available_copies FROM books WHERE id=?', (book_id,))
    row = cur.fetchone()
    if row is None:
        conn.close()
        return False, 'Book not found'
    if row['available_copies'] <= 0:
        conn.close()
        return False, 'No copies available'
    # borrow
    cur.execute('UPDATE books SET available_copies = available_copies - 1 WHERE id=?', (book_id,))
    cur.execute('INSERT INTO borrows (user_id, book_id) VALUES (?, ?)', (user_id, book_id))
    conn.commit()
    conn.close()
    return True, 'Book borrowed successfully'

def return_book(user_id, book_id):
    conn = db.get_conn()
    cur = conn.cursor()
    # find a borrow record not yet returned
    cur.execute('SELECT id FROM borrows WHERE user_id=? AND book_id=? AND returned_at IS NULL ORDER BY borrowed_at LIMIT 1', (user_id, book_id))
    row = cur.fetchone()
    if row is None:
        conn.close()
        return False, 'No active borrow record found for this user and book'
    borrow_id = row['id']
    cur.execute('UPDATE borrows SET returned_at = CURRENT_TIMESTAMP WHERE id=?', (borrow_id,))
    cur.execute('UPDATE books SET available_copies = available_copies + 1 WHERE id=?', (book_id,))
    conn.commit()
    conn.close()
    return True, 'Book returned successfully'
