import unittest
import os
from lib import db
import models
import sqlite3

class BasicTests(unittest.TestCase):
    DB = os.path.join(os.path.dirname(__file__), '..', 'library.db')

    @classmethod
    def setUpClass(cls):
        # ensure fresh DB
        if os.path.exists(cls.DB):
            os.remove(cls.DB)
        db.init_db()

    def test_add_and_list_book(self):
        bid = models.add_book('Test Book', 'Author', 2)
        books = models.list_books()
        self.assertTrue(any(b['id'] == bid for b in books))

    def test_register_and_list_user(self):
        uid = models.register_user('Tester')
        users = models.list_users()
        self.assertTrue(any(u['id'] == uid for u in users))

    def test_borrow_and_return(self):
        uid = models.register_user('Borrower')
        bid = models.add_book('Borrowable', 'Auth', 1)
        ok, msg = models.borrow_book(uid, bid)
        self.assertTrue(ok)
        # borrowing again should fail (no copies)
        ok2, msg2 = models.borrow_book(uid, bid)
        self.assertFalse(ok2)
        ok3, msg3 = models.return_book(uid, bid)
        self.assertTrue(ok3)
        # now borrow should succeed again
        ok4, msg4 = models.borrow_book(uid, bid)
        self.assertTrue(ok4)

if __name__ == '__main__':
    unittest.main()
