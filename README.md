# Library Management System (Python CLI)

This is a simple Library Management System implemented in Python (CLI) using SQLite.

## Features
- Initialize the database (`--init-db`)
- Add/list books
- Register/list users
- Borrow and return books
- Simple command-line interface (argparse)
- Sample data loader
- Unit tests (unittest)

## Requirements
- Python 3.10+
- No external packages required (uses standard library)

## Quick start
```bash
# create virtual env (optional)
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate

# initialize DB
python main.py --init-db

# load sample data
python main.py --load-sample

# list books
python main.py books list

# add a book
python main.py books add --title "The Hobbit" --author "J.R.R. Tolkien" --copies 3

# register a user
python main.py users register --name "Alice"

# borrow a book
python main.py borrow --user-id 1 --book-id 1

# return a book
python main.py return --user-id 1 --book-id 1
```

## Run tests
```bash
python -m unittest discover -v
```
