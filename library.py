class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, book):
        self.books.append(book)

    def find_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            self.books.remove(book)
            return True
        return False

    def add_student(self, student):
        self.students.append(student)

    def find_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            return True
        return False

    def borrow_book(self, book_id):
        book = self.find_book(book_id)
        if book and book.quantity > 0:
            book.quantity -= 1
            return True
        return False

    def return_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            book.quantity += 1
            return True
        return False