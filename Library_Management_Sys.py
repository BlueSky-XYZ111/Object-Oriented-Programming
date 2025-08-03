class Library:
    def __init__(self, list , name):
        self.booklist = list
        self.name = name 
        self.lendDict = {}

    def displayBooks(self):
        print(f"{self.name} , we have the following books in our library: ")
        for book in self.booklist:
            print(book)

    def lendBook(self , user , book):
        if book not in self.booklist:
            print(f"Sorry , we don't have that book.")

        elif book in self.lendDict:
            print(f"The book is already being used by {self.lendDict[book]}")
        
        else:
            self.lendDict[book] = user
            print("Lender-book database has been updated . You can take the book now.")

    def addBook(self , book):
        self.booklist.append(book)
        print(f"{book} has been added to the booklist.")

    def returnBook(self , book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("Book has been returned.")
        
        else:
             print("That book wasn't borrowed from us.")


if __name__ == '__main__':
    books = Library(['Python', 'Sherlock Holmes', 'Harry Potter' , 'C++' ] , "Easy Library" )

    user_name = input(f"Welcome to Easy Library!\n Please enter your name: ")

    while True:
        print(f"\nHello {user_name} , welcome to the {books.name} . Please choose an option:  ")
        print("1. Display all books\n2. Borrow a book\n3. Add a book\n4. Return a book\n5. Quit")

        user_choice = input("Enter your choice to continue: ")

        if user_choice not in ['1','2','3','4','5']:
            print("Please enter a valid option.")
            continue

        elif user_choice == '1' :
            books.displayBooks()

        elif user_choice == '2' :
            book = input("Enter the name of the book you want to borrow: ")       
            books.lendBook(user_name, book)

        elif user_choice == '3' :
            book = input("Enter the name of the book you want to add: ")
            books.addBook(book)

        elif user_choice == '4' :
            book = input("Enter the name of the book you want to return: ")
            books.returnBook(book)

        elif user_choice == '5' :
            print(f"Thank you for using the library, {user_name} ! ")
            break
        
    

            



