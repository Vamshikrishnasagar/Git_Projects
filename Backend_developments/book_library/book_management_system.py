class Books:
    def __init__(self, name):
        self.__name = name
        self.lib_books = []

    def view_books(self):
        if not self.lib_books:
            print(f"No books available in {self.__name}, please come back later.")
        else:
            print(f"Available books in library:\n{', '.join(self.lib_books)}")

    def search_book(self):
        book_name = input("Enter the name of the book you want to search: ")
        if book_name in self.lib_books:
            print(f"{book_name} is available in {self.__name}.")
        else:
            print(f"{book_name} is not available in {self.__name}.")

    def add_book(self):
        book_name = input("Enter the name of the book you want to add: ")
        self.lib_books.append(book_name)
        print(f"{book_name} has been added to {self.__name}.")

    def remove_book(self):
        book_name = input("Enter the name of the book you want to remove: ")
        if book_name in self.lib_books:
            self.lib_books.remove(book_name)
            print(f"{book_name} has been removed from {self.__name}.")
        else:
            print(f"{book_name} is not available in {self.__name}.")

    def get_lib_books(self):
        print(f"Welcome to {self.__name}!")
        while True:
            choice = input(
                "\n1. View available books"
                "\n2. Search for a book"
                "\n3. Add a book"
                "\n4. Remove a book"
                "\n5. Exit\nChoice: "
            )
            if choice == '1':
                self.view_books()
            elif choice == '2':
                self.search_book()
            elif choice == '3':
                self.add_book()
            elif choice == '4':
                self.remove_book()
            elif choice == '5':
                print(f"Exiting {self.__name} library system.")
                break
            else:
                print("Invalid choice. Please try again.")

def main():
    library = Books("City Library")
    library.get_lib_books()

if __name__ == "__main__":
    main()