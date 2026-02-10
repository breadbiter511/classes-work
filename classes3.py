class Book():
    sides = 2
    title = "harry potter"
    pages = 200
    chapters = 20
    authors = 1

    def pageflipping(self):
        print("page was flipped")

    def reading(self):
        print("someone is reading the book")

    def analysing(self):
        print("someones is analysing the book")

harry_potter_1stbook = Book()
harry_potter_2ndbook = Book()
harry_potter_3rdbook = Book()

print(harry_potter_3rdbook.pages)
print(harry_potter_3rdbook.title)
harry_potter_1stbook.reading()
harry_potter_2ndbook.pageflipping()
harry_potter_3rdbook.analysing()