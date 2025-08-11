#!/usr/bin/env python3
"""Library Management System - CLI entrypoint"""
import argparse
from lib import db
import models
import sys

def main():
    parser = argparse.ArgumentParser(description='Library Management System CLI')
    parser.add_argument('--init-db', action='store_true', help='Initialize the database')
    parser.add_argument('--load-sample', action='store_true', help='Load sample data')
    subparsers = parser.add_subparsers(dest='cmd')

    # books
    books_p = subparsers.add_parser('books', help='Book operations')
    books_sp = books_p.add_subparsers(dest='books_cmd')
    b_list = books_sp.add_parser('list', help='List all books')
    b_add = books_sp.add_parser('add', help='Add a book')
    b_add.add_argument('--title', required=True)
    b_add.add_argument('--author', default='Unknown')
    b_add.add_argument('--copies', type=int, default=1)

    # users
    users_p = subparsers.add_parser('users', help='User operations')
    users_sp = users_p.add_subparsers(dest='users_cmd')
    u_register = users_sp.add_parser('register', help='Register a user')
    u_register.add_argument('--name', required=True)
    u_list = users_sp.add_parser('list', help='List users')

    # borrow / return
    borrow_p = subparsers.add_parser('borrow', help='Borrow a book')
    borrow_p.add_argument('--user-id', type=int, required=True)
    borrow_p.add_argument('--book-id', type=int, required=True)

    return_p = subparsers.add_parser('return', help='Return a book')
    return_p.add_argument('--user-id', type=int, required=True)
    return_p.add_argument('--book-id', type=int, required=True)

    args = parser.parse_args()
    if args.init_db:
        db.init_db()
        print('Database initialized.')
        sys.exit(0)
    if args.load_sample:
        db.init_db()
        import sample_data
        sample_data.load_sample()
        print('Sample data loaded.')
        sys.exit(0)

    if args.cmd == 'books':
        if args.books_cmd == 'list':
            for b in models.list_books():
                print(f"{b['id']}: {b['title']} — {b['author']} (copies available: {b['available_copies']})")
        elif args.books_cmd == 'add':
            book_id = models.add_book(args.title, args.author, args.copies)
            print(f"Added book id={book_id}")
        else:
            parser.print_help()
    elif args.cmd == 'users':
        if args.users_cmd == 'register':
            uid = models.register_user(args.name)
            print(f"Registered user id={uid}")
        elif args.users_cmd == 'list':
            for u in models.list_users():
                print(f"{u['id']}: {u['name']}")
        else:
            parser.print_help()
    elif args.cmd == 'borrow':
        ok, msg = models.borrow_book(args.user_id, args.book_id)
        print(msg)
    elif args.cmd == 'return':
        ok, msg = models.return_book(args.user_id, args.book_id)
        print(msg)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
