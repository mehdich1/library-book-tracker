import csv, os, datetime as dt

now = dt.datetime.now().year
header = ["title", "author", "year", "status"]

if not os.path.exists("books.csv"):
    with open("books.csv", 'w', newline='') as f:
        book = csv.DictWriter(f, fieldnames=header)
        book.writeheader()

def add_book():
    title = input("Book's title: ").strip().title()
    while not title:
        print("This field can't be empty.")
        title = input("Book's title: ").strip().title()
    author = input("Book's author name: ").strip().title()
    while not author:
        print("This field can't be empty.")
        author = input("Book's author name: ").strip().title()
    while True:
        try:
            year = int(input("Book's year of release: "))
            if 1500 < year < now:
                break
            else:
                print("Year must be between 1500 and", now)
        except ValueError:
            print("Year must be an integer.")

    status = input("Book's status (available/borrowed): ").lower().strip()
    while not status:
        print("This field must be filled.")
        status = input("Book's status (available/borrowed): ").lower().strip()
    while status not in ["available", "borrowed"]:
        print("Status must be either 'available' or 'borrowed'.")
        status = input("Book's status (available/borrowed): ").lower().strip()
    with open("books.csv", 'a', newline='') as f:
        book = csv.DictWriter(f, fieldnames=header)
        book.writerow({'title': title, 'author': author, 'year': year, 'status': status})

def list_books():
    with open("books.csv", 'r') as f:
        books = csv.DictReader(f)
        listed_books = list(books)
        if not listed_books:
            print("Empty file.")
        else:
            for index, row in enumerate(listed_books, start=1):
                print(f"""{index}- Book's name: {row['title']}
   Author: {row['author']}
   Year: {row['year']}
   Status: {row['status']}""")

def update_book():
    with open("books.csv", 'r') as f:
        books = list(csv.DictReader(f))
        if not books:
            print("No books to update.")
            return
        else:
            for index, row in enumerate(books, start=1):
                print(f"""{index}- Book's name: {row['title']}
   Author: {row['author']}
   Year: {row['year']}
   Status: {row['status']}""")
        while True:
            try:
                c = int(input("Index of book you want to update: "))
                if 1 <= c <= len(books):
                    break
                else:
                    print("Invalid choice. Try again.")
            except ValueError:
                print("Not valid index. Try again.")
        chosen = books[c - 1]
        new_title = input(f"New title (leave empty to keep '{chosen['title']}'): ").strip()
        if new_title:
            chosen['title'] = new_title.title()
        new_author = input(f"New author (leave empty to keep '{chosen['author']}'): ").strip()
        if new_author:
            chosen['author'] = new_author.title()
        while True:
            try:
                new_year = input(f"New year of release (leave empty to keep '{chosen['year']}'): ")
                if not new_year:
                    break
                new_year = int(new_year)
                if 1500 < new_year < now:
                    chosen['year'] = new_year
                    break
                else:
                    print("Year must be between 1500 and", now)
            except ValueError:
                print("Year must be an integer. Try again.")
        new_status = input(f"New book's status ((available/borrowed) or leave empty to keep '{chosen['status']}'): ").lower().strip()
        if new_status:
            while new_status not in ["available", "borrowed"]:
                print("Status must be either 'available' or 'borrowed'.")
                new_status = input(f"New book's status ((available/borrowed) or leave empty to keep '{chosen['status']}'): ").lower().strip()
            chosen['status'] = new_status
    with open("books.csv", 'w', newline='') as f:
        book = csv.DictWriter(f, fieldnames=header)
        book.writeheader()
        book.writerows(books)

def delete_book():
    with open("books.csv", 'r') as f:
        books = list(csv.DictReader(f))
        if not books:
            print("No books to update.")
            return
        else:
            for index, row in enumerate(books, start=1):
                print(f"""{index}- Book's name: {row['title']}
   Author: {row['author']}
   Year: {row['year']}
   Status: {row['status']}""")
        while True:
            try:
                c = int(input("Index of book you want to delete: "))
                if 1 <= c <= len(books):
                    break
                else:
                    print("invalid choice. Try again.")
            except ValueError:
                print("Not valid index. Try again.")
        chosen = books[c - 1]
        books.remove(chosen)
        print(f"Book '{chosen['title']}' removed successfully.")
        with open("books.csv", 'w', newline='') as f:
            book = csv.DictWriter(f, fieldnames=header)
            book.writeheader()
            book.writerows(books)

while True:
    print("""
_ Choose an option:
- 'a': To add a book
- 'l': To list books
- 'u': To update a book
- 'd': To remove a book
- 'q': To quit
          """)
    
    while True:
        choice = input("Option: ").strip().lower()
        if choice in ['a', 'l', 'u', 'd', 'q']:
            break
        else:
            print("Invalid option. Try again.")
    if choice == 'a':
        add_book()
    if choice == 'l':
        list_books()
    if choice == 'u':
        update_book()
    if choice == 'd':
        delete_book()
    if choice == 'q':
        while True:
            s = input("Are you sure you want to quit? (Y/n): ").strip().lower()
            if s in ['y', 'n']:
                break
            else:
                print("Not valid option. Try again")
        if s == 'y':
            print("End of session.")
            break
