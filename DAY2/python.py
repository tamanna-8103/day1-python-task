class Book:
    def __init__(self, title, author, pages):
        if pages <= 0:
            raise ValueError("Number of pages must be greater than zero.")
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book}")

    def show_books(self):
        for book in self.books:
            print(book)

my_lib = Library()
book1 = Book("Ramayana", "Valmiki", 500)
my_lib.add_book(book1)
my_lib.show_books()
book2 = Book("Ramaya", "Valmiki", -10)
my_lib.add_book(book1)
my_lib.show_books()