from models import add_book, register_user

def load_sample():
    # sample books
    add_book('1984', 'George Orwell', 3)
    add_book('To Kill a Mockingbird', 'Harper Lee', 2)
    add_book('Clean Code', 'Robert C. Martin', 1)
    # sample users
    register_user('Alice')
    register_user('Bob')

if __name__ == '__main__':
    load_sample()
    print('Sample data added.')
